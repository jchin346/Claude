"""Collect dated Amazon US reviews for every ASIN in data/products.csv via an Apify actor.

Requires:
  APIFY_TOKEN   - your Apify API token (store it as an environment secret, never commit it)
  APIFY_ACTOR   - the actor id, e.g. "someuser~amazon-reviews-scraper". Pick one in the Apify Store and
                  check its input schema; adjust build_input() below if its field names differ.
Optional:
  APIFY_MAX_REVIEWS_PER_ASIN (default 500)

Writes data/reviews.csv (appends, deduplicated by review_id) and logs anything the actor could not
reach to data/access_log.csv, so gaps are visible rather than silent.

Scraping Amazon is against Amazon's Conditions of Use. The account holder carries that risk.
An alternative that avoids it: drop a licensed/exported review CSV with the same columns into data/reviews.csv.
"""
import csv
import os
import sys
from datetime import datetime, timezone

from .common import DATA, http_json

FIELDS = ["ticker", "asin", "review_id", "date", "rating", "title", "text", "verified", "source_url", "collected_at"]


def build_input(asin, max_reviews):
    # Generic shape used by most Amazon review actors. CHECK against your actor's input schema.
    return {
        "productUrls": [{"url": f"https://www.amazon.com/dp/{asin}"}],
        "maxReviews": max_reviews,
        "sort": "recent",
        "country": "US",
    }


def normalise(item, ticker, asin):
    """Map an actor's output item to our columns, tolerating common field-name variants."""
    g = lambda *ks: next((item[k] for k in ks if item.get(k) not in (None, "")), "")
    date = str(g("date", "reviewDate", "ratingDate", "reviewedIn"))
    return {
        "ticker": ticker,
        "asin": g("asin", "productAsin") or asin,
        "review_id": g("reviewId", "id", "review_id"),
        "date": date,
        "rating": g("rating", "ratingScore", "stars"),
        "title": g("title", "reviewTitle"),
        "text": g("text", "reviewDescription", "reviewText", "body"),
        "verified": g("verified", "isVerified", "verifiedPurchase"),
        "source_url": g("url", "reviewUrl", "productUrl") or f"https://www.amazon.com/dp/{asin}",
        "collected_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }


def main():
    token, actor = os.environ.get("APIFY_TOKEN"), os.environ.get("APIFY_ACTOR")
    if not token or not actor:
        sys.exit("APIFY_TOKEN and APIFY_ACTOR must be set. See the module docstring / README.")
    max_reviews = int(os.environ.get("APIFY_MAX_REVIEWS_PER_ASIN", "500"))
    products = list(csv.DictReader(open(DATA / "products.csv")))
    out = DATA / "reviews.csv"
    seen = set()
    if out.exists():
        seen = {r["review_id"] for r in csv.DictReader(open(out))}
    new_rows, log = [], []
    for p in products:
        url = (f"https://api.apify.com/v2/acts/{actor}/run-sync-get-dataset-items"
               f"?token={token}&timeout=600")
        try:
            items = http_json(url, data=build_input(p["asin"], max_reviews), method="POST", timeout=700)
        except Exception as e:
            log.append({"asin": p["asin"], "ticker": p["ticker"], "status": f"error: {e}", "n": 0})
            continue
        rows = [normalise(i, p["ticker"], p["asin"]) for i in items if isinstance(i, dict)]
        rows = [r for r in rows if r["review_id"] and r["review_id"] not in seen]
        seen.update(r["review_id"] for r in rows)
        new_rows += rows
        dates = sorted(r["date"] for r in rows if r["date"])
        log.append({"asin": p["asin"], "ticker": p["ticker"], "status": "ok", "n": len(rows),
                    "earliest": dates[0] if dates else "", "latest": dates[-1] if dates else ""})
    write_header = not out.exists()
    with open(out, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        if write_header:
            w.writeheader()
        w.writerows(new_rows)
    logf = DATA / "access_log.csv"
    hdr = not logf.exists()
    with open(logf, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["run_at", "ticker", "asin", "status", "n", "earliest", "latest"])
        if hdr:
            w.writeheader()
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")
        for l in log:
            w.writerow({"run_at": now, **l})
    print(f"added {len(new_rows)} reviews; see {logf} for per-ASIN coverage")


if __name__ == "__main__":
    main()
