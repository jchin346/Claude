"""Score each review's tone from -2 (very negative) to +2 (very positive) with Claude.

Requires ANTHROPIC_API_KEY. Model defaults to a small, cheap model (REVIEW_TONE_MODEL to override).
Reads data/reviews.csv, writes data/reviews_scored.csv. Already-scored review_ids are skipped, so
re-runs only pay for new reviews.

Each review is also tagged with reasons (defects, quality_decline, price, durability, usability,
shipping, seller, other) and flagged seller_only when it is about the seller/shipping rather than the
product. Seller-only reviews are kept in the file but excluded from tone averages.
"""
import csv
import json
import os
import sys
import urllib.request

from .common import DATA

MODEL = os.environ.get("REVIEW_TONE_MODEL", "claude-haiku-5-5")
API_URL = os.environ.get("REVIEW_TONE_API_URL", "https://api.anthropic.com/v1/messages")
BATCH = 20

RUBRIC = """You score Amazon product reviews for a research study. For each review return:
- tone: integer -2..2 about the PRODUCT (-2 very negative, -1 negative, 0 mixed/neutral, 1 positive, 2 very positive)
- seller_only: true if the complaint/praise is only about the seller, shipping, packaging or delivery, not the product
- reasons: list from [defects, quality_decline, durability, price, usability, performance, shipping, seller, other]
Judge the text, not just the star rating. Reply with ONLY a JSON array of objects:
[{"review_id": "...", "tone": 0, "seller_only": false, "reasons": []}]"""


def call_claude(batch, key):
    payload = {
        "model": MODEL,
        "max_tokens": 4000,
        "system": RUBRIC,
        "messages": [{"role": "user", "content": json.dumps(
            [{"review_id": r["review_id"], "stars": r["rating"], "title": r["title"], "text": r["text"][:2000]}
             for r in batch])}],
    }
    req = urllib.request.Request(API_URL, data=json.dumps(payload).encode(), method="POST", headers={
        "x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        body = json.loads(r.read())
    text = "".join(c.get("text", "") for c in body["content"])
    text = text[text.find("["): text.rfind("]") + 1]
    return {o["review_id"]: o for o in json.loads(text)}


def main():
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit("ANTHROPIC_API_KEY must be set to score reviews.")
    src, dst = DATA / "reviews.csv", DATA / "reviews_scored.csv"
    reviews = list(csv.DictReader(open(src)))
    done = {r["review_id"] for r in csv.DictReader(open(dst))} if dst.exists() else set()
    todo = [r for r in reviews if r["review_id"] not in done]
    fields = list(reviews[0].keys()) + ["tone", "seller_only", "reasons", "scored_by"] if reviews else []
    hdr = not dst.exists()
    with open(dst, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        if hdr:
            w.writeheader()
        for i in range(0, len(todo), BATCH):
            batch = todo[i:i + BATCH]
            try:
                scores = call_claude(batch, key)
            except Exception as e:
                print(f"batch {i // BATCH} failed ({e}); will retry next run")
                continue
            for r in batch:
                s = scores.get(r["review_id"])
                if not s:
                    continue
                w.writerow({**r, "tone": max(-2, min(2, int(s["tone"]))), "seller_only": bool(s.get("seller_only")),
                            "reasons": "|".join(s.get("reasons", [])), "scored_by": MODEL})
            print(f"scored {min(i + BATCH, len(todo))}/{len(todo)}")


if __name__ == "__main__":
    main()
