# Amazon review-tone research

Tests a claim from a social-media reel: that a sudden drop in the tone of a company's Amazon reviews
comes before weaker sales and stock returns. The claim leans on Shunyao (Cynthia) Jin, *"More than words:
Can tone of consumer product reviews help predict firms' fundamentals?"*. The paper reports some predictive
power, concentrated in competitive industries. It does **not** say "almost always".

This repository is research, not a trading system. Nothing here is investment advice.

## Status

| Step | Module | Status |
|---|---|---|
| Quarterly revenue + SEC filing dates | `review_tone/fetch_fundamentals.py` | **Working.** Data in `data/fundamentals/` |
| Daily prices (+ SPY benchmark) | `review_tone/fetch_prices.py` | **Working.** Data in `data/prices/` |
| Map products/ASINs | `data/products.csv` | Started (1 ASIN, from the reel). Needs filling in by hand |
| Collect reviews (Apify) | `review_tone/collect_reviews.py` | Ready, needs `APIFY_TOKEN` + `APIFY_ACTOR` |
| Score tone -2..+2 (Claude) | `review_tone/score_reviews.py` | Ready, needs `ANTHROPIC_API_KEY` |
| Quarterly tone, swing, held-out test, charts, forecast log | `review_tone/analyze.py` | Working (smoke-tested on synthetic data only) |
| Weekly refresh | `weekly_update.sh` | Ready once keys are set |

### Known data gaps
- **SONY**: files 20-F as a foreign private issuer, with no quarterly US-GAAP facts in SEC XBRL. Excluded from fundamentals.
- **SN (SharkNinja)**: only 4 quarters of 10-Q data (it switched from foreign-issuer reporting recently), so it is too short for the prior-four-quarter baseline for now.
- **CLX**: latest derived quarter is Mar 2026. The FY2026 Q4 could not be derived from XBRL.
- Q4 revenue is derived as full year minus Q1–Q3 for most companies.

## Setup

```bash
pip install pandas matplotlib
export SEC_USER_AGENT="your-name your-email"     # SEC requires a contact in the User-Agent
export APIFY_TOKEN=...                           # as an environment secret, never committed
export APIFY_ACTOR=owner~actor-name              # pick an Amazon reviews actor; check its input schema
export ANTHROPIC_API_KEY=...
./weekly_update.sh
```

Then fill `data/products.csv` with the main ASINs for each company, from their official storefronts. Aim for
a few high-volume products per company. Review volume matters more than product count.

You don't have to scrape. Any review export with columns `ticker, asin, review_id, date, rating, title, text`
dropped into `data/reviews.csv` works with the rest of the pipeline. Scraping Amazon breaks its Conditions of Use,
even through a third party, and the account holder carries that risk.

## Method (fixed before looking at results)

- Reviews are assigned to each company's **actual fiscal quarter**, using SEC period boundaries.
- `tone` is the mean of product reviews. Seller/shipping-only reviews are excluded from tone.
- `swing` is this quarter's tone minus the mean of the prior four quarters.
- A **signal** fires when `swing <= -0.2` with at least 30 reviews that quarter (`SWING_THRESHOLD`, `MIN_REVIEWS`).
- Outcomes are measured **after** the quarter ends (no look-ahead):
  - `rev_accel` is next quarter's YoY revenue growth minus this quarter's.
  - `excess_ret` is the stock return minus SPY, from quarter end to 2 trading days after the next results are filed.
- The **last 8 calendar quarters are held out**. Never tune the threshold on them.
- `output/evaluation.md` lists every signal, **misses included**.
- `output/forecast_log.csv` records each run's call before results come out, so live accuracy can be checked later.

## How skeptical to be

A smoke test on *random* synthetic tone showed "100% hit rate" on the held-out set from a single signal.
That is what tiny samples do. Trust a result only if, in the held-out block, outcomes after signals are clearly
worse than the base rate across many signals and several companies. The reel's own Logitech demo
(100 reviews, 6 in the flagged quarter) is far below that bar.
