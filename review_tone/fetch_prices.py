"""Daily adjusted closes from Yahoo Finance's public chart endpoint -> data/prices/<TICKER>.csv.

Also stores SPY as the market benchmark so returns can be measured relative to the market.
Note: this is an unofficial endpoint and can change or rate-limit without notice.
"""
import csv
import json
import sys
from datetime import datetime, timezone

from .common import DATA, TICKERS, http_get


def fetch(ticker, years=6):
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
           f"?range={years}y&interval=1d&events=div,split")
    j = json.loads(http_get(url, headers={"User-Agent": "Mozilla/5.0"}))
    res = j["chart"]["result"][0]
    ts = res["timestamp"]
    adj = res["indicators"].get("adjclose", [{}])[0].get("adjclose") or res["indicators"]["quote"][0]["close"]
    return [(datetime.fromtimestamp(t, tz=timezone.utc).date().isoformat(), a) for t, a in zip(ts, adj) if a is not None]


def main(tickers=None):
    outdir = DATA / "prices"
    outdir.mkdir(parents=True, exist_ok=True)
    for t in (tickers or TICKERS) + ["SPY"]:
        try:
            rows = fetch(t)
        except Exception as e:
            print(f"{t}: price fetch failed: {e}")
            continue
        with open(outdir / f"{t}.csv", "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["date", "adj_close"])
            w.writerows(rows)
        print(f"{t}: {len(rows)} days ({rows[0][0]} .. {rows[-1][0]})")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
