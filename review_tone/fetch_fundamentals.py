"""Pull quarterly revenue and SEC filing dates from SEC XBRL company facts.

Writes data/fundamentals/<TICKER>.csv with one row per fiscal quarter:
  period_end, fiscal_year, fiscal_quarter, revenue, filed (date the number became public), form
Q4 is derived as full-year minus Q1-Q3 when no standalone Q4 is reported (the usual case).
Foreign private issuers (e.g. SONY, 20-F filer) have no quarterly US-GAAP facts and are skipped.
"""
import csv
import json
import sys
from datetime import date

from .common import CIK, DATA, TICKERS, http_get

REVENUE_TAGS = [
    "RevenueFromContractWithCustomerExcludingAssessedTax",
    "Revenues",
    "SalesRevenueNet",
    "RevenueFromContractWithCustomerIncludingAssessedTax",
]


def _days(a, b):
    return (date.fromisoformat(b) - date.fromisoformat(a)).days


def quarterly_revenue(facts):
    gaap = facts.get("facts", {}).get("us-gaap", {})
    rows = {}
    annual = {}
    for tag in REVENUE_TAGS:
        units = gaap.get(tag, {}).get("units", {}).get("USD", [])
        for f in units:
            if "start" not in f or f.get("form") not in ("10-Q", "10-K", "10-Q/A", "10-K/A"):
                continue
            span = _days(f["start"], f["end"])
            if 80 <= span <= 100:
                key = f["end"]
                # earlier tags in REVENUE_TAGS win; within a tag keep the earliest filing (what the market first saw)
                if key in rows and rows[key]["tag"] != tag:
                    continue
                if key not in rows or f["filed"] < rows[key]["filed"]:
                    rows[key] = {"period_start": f["start"], "period_end": f["end"], "revenue": f["val"],
                                 "filed": f["filed"], "form": f["form"], "tag": tag}
            elif 350 <= span <= 380:
                key = f["end"]
                if key in annual and annual[key]["tag"] != tag:
                    continue
                if key not in annual or f["filed"] < annual[key]["filed"]:
                    annual[key] = {"start": f["start"], "end": f["end"], "val": f["val"], "filed": f["filed"],
                                   "form": f["form"], "tag": tag}
    # derive Q4 = FY - (three quarters inside FY)
    for end, fy in annual.items():
        if end in rows:
            continue
        inside = [r for r in rows.values() if r["period_start"] >= fy["start"] and r["period_end"] < end]
        if len(inside) == 3:
            last_end = max(r["period_end"] for r in inside)
            rows[end] = {"period_start": last_end, "period_end": end,
                         "revenue": fy["val"] - sum(r["revenue"] for r in inside),
                         "filed": fy["filed"], "form": fy["form"] + " (derived Q4)", "tag": fy["tag"]}
    return sorted(rows.values(), key=lambda r: r["period_end"])


def main(tickers=None):
    outdir = DATA / "fundamentals"
    outdir.mkdir(parents=True, exist_ok=True)
    for t in tickers or TICKERS:
        url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{CIK[t]:010d}.json"
        try:
            facts = json.loads(http_get(url))
        except Exception as e:
            print(f"{t}: SEC fetch failed: {e}")
            continue
        rows = quarterly_revenue(facts)
        if not rows:
            print(f"{t}: no quarterly US-GAAP revenue (likely a foreign filer) - skipped")
            continue
        for i, r in enumerate(rows):
            prior = [p for p in rows[:i] if 350 <= _days(p["period_end"], r["period_end"]) <= 380]
            r["revenue_yoy"] = round(r["revenue"] / prior[-1]["revenue"] - 1, 4) if prior and prior[-1]["revenue"] else ""
        with open(outdir / f"{t}.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=["period_start", "period_end", "revenue", "revenue_yoy", "filed", "form", "tag"])
            w.writeheader()
            w.writerows(rows)
        print(f"{t}: {len(rows)} quarters ({rows[0]['period_end']} .. {rows[-1]['period_end']})")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
