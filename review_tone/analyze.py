"""Quarterly tone, the "negative swing", and an honest held-out test against what happened next.

Inputs : data/reviews_scored.csv, data/fundamentals/<T>.csv, data/prices/<T>.csv (+ SPY)
Outputs: output/quarterly_tone.csv, output/evaluation.md, output/forecast_log.csv, output/charts/*.png

Definitions (fixed in advance, NOT tuned on the held-out quarters):
  tone_q        mean tone of product reviews (seller-only excluded) in fiscal quarter q
  swing_q       tone_q minus the mean of the prior four quarters' tone (needs 4 prior quarters)
  signal_q      swing_q <= SWING_THRESHOLD and n_reviews_q >= MIN_REVIEWS
  outcomes (what happened AFTER quarter q ended, so no look-ahead):
    rev_accel   next quarter's YoY revenue growth minus this quarter's YoY growth
    excess_ret  stock return minus SPY from the day after q ends to 2 trading days after the
                next quarter's results were filed with the SEC
  held-out set  the last HOLDOUT_QUARTERS calendar quarters across the basket
"""
import os
from pathlib import Path

import pandas as pd

from .common import DATA, OUT, TICKERS

SWING_THRESHOLD = float(os.environ.get("SWING_THRESHOLD", "-0.2"))
MIN_REVIEWS = int(os.environ.get("MIN_REVIEWS", "30"))
HOLDOUT_QUARTERS = int(os.environ.get("HOLDOUT_QUARTERS", "8"))


def load_fundamentals(t):
    p = DATA / "fundamentals" / f"{t}.csv"
    if not p.exists():
        return None
    f = pd.read_csv(p, parse_dates=["period_start", "period_end", "filed"])
    return f.sort_values("period_end").reset_index(drop=True)


def load_prices(t):
    p = DATA / "prices" / f"{t}.csv"
    return pd.read_csv(p, parse_dates=["date"]).set_index("date")["adj_close"] if p.exists() else None


def assign_quarter(dates, fund):
    """Map review dates to the company's fiscal quarter end using actual SEC period boundaries."""
    bins = fund[["period_start", "period_end"]]
    out = pd.Series(pd.NaT, index=dates.index)
    for _, b in bins.iterrows():
        out[(dates > b.period_start) & (dates <= b.period_end)] = b.period_end
    return out


def window_return(px, start, end):
    s, e = px[px.index > start], px[px.index <= end]
    if s.empty or e.empty or e.index[-1] <= s.index[0]:
        return None
    return e.iloc[-1] / s.iloc[0] - 1


def quarterly_table(reviews):
    spy = load_prices("SPY")
    rows = []
    for t in sorted(reviews.ticker.unique()):
        fund, px = load_fundamentals(t), load_prices(t)
        if fund is None:
            print(f"{t}: no SEC quarterly data - excluded")
            continue
        r = reviews[reviews.ticker == t].copy()
        r["fq"] = assign_quarter(r.date, fund)
        r = r.dropna(subset=["fq"])
        prod = r[~r.seller_only]
        g = prod.groupby("fq").agg(tone=("tone", "mean"), n_reviews=("tone", "size"),
                                   pct_negative=("tone", lambda s: (s < 0).mean()))
        g["n_seller_only"] = r[r.seller_only].groupby("fq").size()
        g = g.reindex(fund.period_end).rename_axis("fq")  # keep empty quarters visible
        g["n_reviews"] = g.n_reviews.fillna(0).astype(int)
        g["n_seller_only"] = g.n_seller_only.fillna(0).astype(int)
        g["baseline"] = g.tone.shift(1).rolling(4, min_periods=4).mean()
        g["swing"] = g.tone - g.baseline
        g = g.reset_index().merge(fund[["period_end", "revenue", "revenue_yoy", "filed"]],
                                  left_on="fq", right_on="period_end", how="left").drop(columns="period_end")
        g["next_revenue_yoy"] = g.revenue_yoy.shift(-1)
        g["next_filed"] = g.filed.shift(-1)
        g["rev_accel"] = g.next_revenue_yoy - g.revenue_yoy
        ex = []
        for _, q in g.iterrows():
            if px is None or spy is None or pd.isna(q.next_filed):
                ex.append(None)
                continue
            after = px[px.index >= q.next_filed].index
            end = after[min(2, len(after) - 1)] if len(after) else None
            a, b = (window_return(px, q.fq, end), window_return(spy, q.fq, end)) if end is not None else (None, None)
            ex.append(a - b if a is not None and b is not None else None)
        g["excess_ret"] = ex
        g.insert(0, "ticker", t)
        rows.append(g)
    if not rows:
        return pd.DataFrame()
    q = pd.concat(rows, ignore_index=True)
    q["enough_reviews"] = q.n_reviews >= MIN_REVIEWS
    q["signal"] = q.enough_reviews & (q.swing <= SWING_THRESHOLD)
    q["cal_q"] = q.fq.dt.to_period("Q")
    return q


def evaluate(q):
    testable = q.dropna(subset=["swing"])
    testable = testable[testable.enough_reviews]
    lines = ["# Review-tone evaluation", "",
             f"Rule fixed in advance: signal when swing <= {SWING_THRESHOLD} with >= {MIN_REVIEWS} product reviews.",
             f"Held-out set: last {HOLDOUT_QUARTERS} calendar quarters. Nothing was tuned on it.", ""]
    if testable.empty:
        lines.append("**No testable quarters yet** (need 5+ consecutive quarters of reviews with enough volume).")
        return "\n".join(lines)
    cutoff = sorted(testable.cal_q.unique())[-HOLDOUT_QUARTERS:][0] if testable.cal_q.nunique() > HOLDOUT_QUARTERS else None
    sets = {"in-sample (history)": testable[testable.cal_q < cutoff] if cutoff is not None else testable.iloc[0:0],
            "HELD-OUT": testable[testable.cal_q >= cutoff] if cutoff is not None else testable}
    if cutoff is None:
        lines.append(f"_Fewer than {HOLDOUT_QUARTERS + 1} testable quarters: everything is treated as held-out._\n")
    for name, d in sets.items():
        lines += [f"## {name}: {len(d)} company-quarters, {int(d.signal.sum())} signals", ""]
        if d.empty:
            continue
        for col, label in [("rev_accel", "next-quarter revenue growth acceleration"),
                           ("excess_ret", "excess return vs SPY through next results")]:
            dd = d.dropna(subset=[col])
            if dd.empty:
                continue
            sig, rest = dd[dd.signal], dd[~dd.signal]
            corr = dd[["swing", col]].corr(method="spearman").iloc[0, 1] if len(dd) > 2 else float("nan")
            lines.append(f"- **{label}**: signal mean {sig[col].mean():+.3f} (n={len(sig)}) vs "
                         f"no-signal mean {rest[col].mean():+.3f} (n={len(rest)}); "
                         f"share negative after a signal {(sig[col] < 0).mean() if len(sig) else float('nan'):.0%} "
                         f"vs base rate {(dd[col] < 0).mean():.0%}; Spearman(swing, outcome) {corr:+.2f}")
        lines.append("")
        sig = d[d.signal]
        if len(sig):
            lines += ["| ticker | quarter | n | tone | swing | rev_accel | excess_ret | hit? |", "|---|---|---|---|---|---|---|---|"]
            for _, s in sig.iterrows():
                hit = "yes" if (s.rev_accel < 0 if pd.notna(s.rev_accel) else False) else ("pending" if pd.isna(s.rev_accel) else "MISS")
                lines.append(f"| {s.ticker} | {s.fq.date()} | {s.n_reviews} | {s.tone:.2f} | {s.swing:+.2f} | "
                             f"{'' if pd.isna(s.rev_accel) else f'{s.rev_accel:+.3f}'} | "
                             f"{'' if pd.isna(s.excess_ret) else f'{s.excess_ret:+.3f}'} | {hit} |")
            lines.append("")
    lines += ["## How to read this",
              "- A real signal shows up as worse outcomes after signals than the base rate, in the HELD-OUT block,",
              "  across several companies. A handful of signals proves nothing either way.",
              "- 'hit?' uses revenue acceleration < 0. Misses are listed on purpose.",
              "- Not investment advice."]
    return "\n".join(lines)


def charts(q, outdir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    outdir.mkdir(parents=True, exist_ok=True)
    for t, d in q.groupby("ticker"):
        d = d.dropna(subset=["tone"])
        if d.empty:
            continue
        fig, (a1, a2) = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
        a1.plot(d.fq, d.tone, marker="o", label="mean tone")
        a1.plot(d.fq, d.baseline, ls="--", color="grey", label="prior-4-quarter baseline")
        for _, r in d[~d.enough_reviews].iterrows():
            a1.annotate(f"n={r.n_reviews}", (r.fq, r.tone), fontsize=7, color="red")
        a1.set_ylabel("tone (-2..+2)"); a1.legend(fontsize=8); a1.set_title(f"{t}: product-review tone by fiscal quarter")
        cols = ["#c0392b" if s else "#7f8c8d" for s in d.signal]
        a2.bar(d.fq, d.swing.fillna(0), width=60, color=cols)
        a2.axhline(SWING_THRESHOLD, ls=":", color="#c0392b"); a2.set_ylabel("swing vs baseline")
        fig.tight_layout(); fig.savefig(outdir / f"{t}_tone.png", dpi=110); plt.close(fig)


def main(reviews_path=None, out=None):
    out = Path(out or OUT)
    src = Path(reviews_path or DATA / "reviews_scored.csv")
    if not src.exists():
        raise SystemExit(f"{src} not found. Run collect_reviews and score_reviews first (see README).")
    r = pd.read_csv(src, parse_dates=["date"])
    r["seller_only"] = r.seller_only.astype(str).str.lower().isin(["true", "1"])
    r = r[r.ticker.isin(TICKERS)]
    q = quarterly_table(r)
    out.mkdir(parents=True, exist_ok=True)
    if q.empty:
        raise SystemExit("No reviews mapped to any SEC fiscal quarter.")
    q.drop(columns="cal_q").to_csv(out / "quarterly_tone.csv", index=False)
    (out / "evaluation.md").write_text(evaluate(q))
    charts(q, out / "charts")
    # forecast log: latest quarter per ticker, appended once per run so calls are on record before results land
    latest = q.dropna(subset=["tone"]).sort_values("fq").groupby("ticker").tail(1)
    log = out / "forecast_log.csv"
    stamp = pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%d")
    entry = latest.assign(logged_at=stamp)[["logged_at", "ticker", "fq", "n_reviews", "tone", "baseline", "swing", "signal"]]
    entry.to_csv(log, mode="a", header=not log.exists(), index=False)
    print((out / "evaluation.md").read_text())


if __name__ == "__main__":
    import sys
    main(*sys.argv[1:])
