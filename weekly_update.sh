#!/usr/bin/env bash
# Weekly refresh: new filings + prices, new reviews, score new reviews, re-run analysis.
# Needs APIFY_TOKEN, APIFY_ACTOR, ANTHROPIC_API_KEY and SEC_USER_AGENT in the environment.
set -euo pipefail
cd "$(dirname "$0")"
python3 -m review_tone.fetch_fundamentals
python3 -m review_tone.fetch_prices
python3 -m review_tone.collect_reviews
python3 -m review_tone.score_reviews
python3 -m review_tone.analyze
