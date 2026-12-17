# Do "smart money" / "dumb money" tracked-trader signals carry a tradable edge?

Evidence-quality labels used below:
- **[A]** Peer-reviewed top journal (JF, RFS, JFQA, Mgmt Sci) or widely cited NBER/SSRN with published version
- **[B]** Working paper (NBER/CEPR/arXiv) not yet peer-reviewed, or peer-reviewed field journal
- **[C]** Vendor/industry analytics, blog, crypto news aggregator: method opaque, often commercially motivated

Research as of December 2026. Several primary pages (NBER, CEPR) returned 403 to the fetch tool; abstracts were read via RePEc/IDEAS or search snippets where noted.

## 1. Does trader performance persist, so that following leaderboard "top performers" works?

### Takeaway
The best evidence says skill exists in a very small tail and does persist: in Taiwan, prior-year top day traders kept outperforming the next year. But more than 99% of traders show no reliable skill, and raw leaderboards mix skill with leverage, luck and a single lucky month. Leaderboards have some signal only after heavy filtering on risk-adjusted, multi-period metrics. Copy-trading platforms themselves tend to push risk-taking up. Crypto and prediction-market leaderboard evidence is mostly vendor-grade [C] and shows weak persistence.

### Cited Findings
**For persistence (the "follow the top" side)**
- [A] Barber, Lee, Liu & Odean, "The Cross-Section of Speculator Skill" (J. Financial Markets 2014; Taiwan, all day traders 1992–2006). The 500 top-ranked day traders in year y went on to earn 49.5 bps/day before fees and 28.1 bps/day after fees in year y+1. Bottom-ranked traders earned −17.5 bps/day before fees and −34.2 bps/day after. The top-minus-bottom spread exceeds 60 bps/day. The authors call it "clear performance persistence." — [Working paper PDF](https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf); [RePEc](https://ideas.repec.org/a/eee/finmar/v18y2014icp1-24.html)
- [A] Same paper: day trading is only about 6% of the top group's capital at risk, so their total-portfolio alpha is only about 2.0 bps/day (over 5 percentage points a year). Only the top 2 groups (about 1,000 traders) earn reliably positive alpha on the total portfolio. — [PDF](https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf)
- [A] Chen, De, Hu & Hwang (RFS 2014). Views in Seeking Alpha articles and comments predicted future returns and earnings surprises (2005–2012, about 100k articles/comments). A 1-point higher share of negative words in an article was linked to 0.38% lower future abnormal returns. — [RePEc](https://ideas.repec.org/a/oup/rfinst/v27y2014i5p1367-1403..html); [Alpha Architect summary](https://alphaarchitect.com/2018/01/16/academic-research-insight-surprise-seeking-alpha-opinions-have-investment-value/)

**Against persistence / against following leaderboards**
- [A] Same Taiwan paper: about 360,000 people day trade in an average year. About 13% profit net of fees in a typical year, but under 1% (about 1,000) outperform consistently. So a one-year "profitable" list is mostly noise. Day traders ranked below the top 10,000 lose about 5.7 bps/day (over 15 percentage points a year). — [PDF](https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf)
- [A] Aggregate Taiwan day-trader performance net of fees was negative in every one of the 15 years studied. Most new traders lose money and quit. — [Barber et al. learning paper](https://faculty.haas.berkeley.edu/odean/papers/day%20traders/day%20trading%20and%20learning%20110217.pdf)
- [A] Apesteguia, Oechssler & Weidenholzer, "Copy Trading," Management Science 66(12), 2020. In a lab experiment, seeing others' results raises risk-taking, and being able to copy directly raises it further. Successful traders may have succeeded through higher risk rather than skill. — [BSE](https://bse.eu/research/publications/copy-trading); [RePEc](https://econpapers.repec.org/RePEc:inm:ormnsc:v:66:y:12:i:2020:p:5608-5622)
- [B/C] eToro copy-trading studies: a Univ. of Vienna thesis could not conclude that social trading consistently beats the S&P 500. An arXiv paper on eToro mirroring frames copiers as losing money. A Bond University study (about 25M trades, 250k users) reports impulsive behavior and recommends showing risk-adjusted or median returns instead of rare big wins. — [Vienna thesis](https://utheses-gateway.univie.ac.at/api/document/get/file/73534); [arXiv 2507.01817](https://www.arxiv.org/pdf/2507.01817); [Bond Univ.](https://bond.edu.au/news/fomo-wrecking-your-portfolio)
- [B] Polymarket (CEPR DP21615): across 588M trades (about $67B volume), the top 1% of profitable users captured 76.5% of profits. Gains are highly concentrated. — [CEPR](https://cepr.org/publications/dp21615) (abstract via search snippet; page 403 to fetch)
- [C] Polymarket persistence: one analysis of 242,640 traders found only 28.6% of top-quartile early performers stayed in the top quartile later. Shares of profitable traders conflict across sources (about 30% profitable per one 1.7M-wallet analysis vs. 72% per another). — [Cryptonews](https://cryptonews.com/news/70-of-polymarket-traders-lost-money-as-top-0-04-captured-most-profits-research/); [Delta Confidence](https://deltaconfidence.substack.com/p/the-1-problem); [Bloomberg (paywalled)](https://bloomberg.com/news/newsletters/2026-04-29/most-traders-lose-on-polymarket-and-winners-look-like-bots)
- [C] Hyperliquid (Hyperdash, vendor): cohort was the top 200 by all-time PnL with ≥$100k equity, minus market makers/algos, leaving 155 directional traders (Dec 2025–Oct 2026). Results:
  - Only 28 of the 155 were profitable in up, down and sideways BTC months.
  - 107 of 135 profitable traders made more than half their profit in a single month.
  - Only 6 of 135 were profitable in ≥9 of 11 months.
  - 50 of 155 had drawdowns of more than 50%.
  - Only 7 traders were in both the top 20 by PnL and the top 20 by 365-day Sharpe. Median max drawdown was 44% for the PnL top 20 vs. 18% for the Sharpe top 20.
  - Leaderboard entries can be linked sub-accounts or algos.
  - Source: [Hyperdash](https://hyperdash.com/blog/how-to-analyze-trader-performance-on-hyperliquid)
- [C] Hyperliquid share of profitable traders: about 14–17% profitable in mid-2025 samples, and about 75% of addresses losing in a 2026 report. Profitable accounts tend to be algorithmic or high-conviction asymmetric bets. — [The Coin Republic](https://www.thecoinrepublic.com/2025/06/16/hyperliquid-crypto-only-166-of-1000-traders-profitable-whats-going-on/); [HTX news](https://www.htx.com/news/data-75-of-traders-on-hyperliquid-are-losing-money-what-are-R2h1lIXH/)

### Inferences
- **Polymarket persistence is near chance.** If ranks were random, 25% of top-quartile traders would stay in the top quartile. The reported 28.6% (a [C] source) implies very weak persistence on Polymarket.
- **The Taiwan result is the strongest pro-"follow" evidence, but it does not carry over directly to copying.** Day-trade alpha is earned intraday at the moment of the trade, and much of it is likely lost by the time a Telegram alert reaches a follower (see Q3 on latency).
- **Survivorship and selection bias.** All-time-PnL leaderboards show only the winners who survived. Those winners are disproportionately high-leverage. Ranking by drawdown-adjusted, multi-regime consistency is better supported than ranking by PnL.
- **For the user's "trend across tracked accounts" idea**, the evidence suggests:
  - weight accounts by risk-adjusted track record, not PnL;
  - expect most tracked accounts to add noise;
  - expect the signal to be dominated by a handful of accounts.

### Gaps
- I found no peer-reviewed study of Hyperliquid or perp-DEX leaderboard persistence. The evidence there is vendor-grade.
- No peer-reviewed out-of-sample test of following eToro "Popular Investors" with realistic costs was found. The Tallinn thesis (28 eToro copy-portfolios, Jensen's alpha) is relevant, but its conclusions were not retrieved: [TalTech](https://digikogu.taltech.ee/en/Download/9c402020-d23e-447e-bcba-e41823baa02d).
- I could not verify how the account universe behind stupidmoney.ai / the Telegram group is chosen, which determines how bad its survivorship bias is.

## 2. Do "dumb money" signals (retail herding, COT speculators) work as contrarian/fade signals?

### Takeaway
Fading the most extreme retail attention-driven buying has solid support: Robinhood herding stocks underperform. But retail flow is not uniformly "dumb." Across the broad cross-section, retail order imbalance has often predicted returns positively. That effect is concentrated outside attention stocks and appears to have weakened after 2015. COT "smart vs. dumb money" positioning has weak or no forecasting power in most tests.

### Cited Findings
**For fading retail**
- [A] Barber, Huang, Odean & Schwarz, "Attention-Induced Trading and Returns: Evidence from Robinhood Users," J. Finance (Dec 2022):
  - Intense Robinhood buying predicts negative returns: average 20-day abnormal returns of −4.7% for each day's top stocks purchased.
  - Herding is predictable from attention proxies (lagged absolute returns, abnormal volume).
  - Press summaries cite about −5% over the next month and reversals of about 9% in the most extreme herding events.
  - Sources: [IIMB-hosted PDF](https://iimb.ac.in/sites/default/files/inline-files/attention-induced-trading.pdf); [WUSTL profile](https://profiles.wustl.edu/en/publications/attention-induced-trading-and-returns-evidence-from-robinhood-use/); [UC Davis summary](https://www.ucdavis.edu/curiosity-gap/what-effect-brokerage-robinhood-having-stock-market/)
- [A] Barber, Lin & Odean, "Resolving a Paradox: Retail Trades Positively Predict Returns but Are Not Profitable," JFQA 59(6), 2024. Long–short strategies on retail order imbalance earn −14.8% annualized among stocks with heavy retail trading, but +6.6% among other stocks. Smaller retail trades perform worse. At longer horizons, retail imbalance negatively predicts returns. — [Cambridge (open access)](https://cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/resolving-a-paradox-retail-trades-positively-predict-returns-but-are-not-profitable/6AAA9078F50C2597F44D73FA6A8E3F0D); [Author PDF](https://faculty.haas.berkeley.edu/odean/Papers%20current%20versions/resolving_a_paradox_retail_trades_positively_predict_returns_but_are_not_profitable.pdf)
- [A] Barber, Lee, Liu & Odean (RFS 2009, "Just How Much Do Individual Investors Lose"): aggregate losses of Taiwan individual investors exceed 2% of Taiwan's annual GDP (cited in the 2011 day-trading paper). — [PDF](https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/justhowmuchdoindividualinvestorslose_rfs_2009.pdf)

**Against fading retail (retail as "smart" or uninformative)**
- [A] Boehmer, Jones, Zhang & Zhang, "Tracking Retail Investor Activity," J. Finance 76(5), 2021. Marketable retail order imbalance positively predicts future cross-sectional returns. About half of that comes from order-flow persistence and liquidity provision, and the other half is attributed to possibly informed trading. Aggregate retail imbalance does not predict market returns (stock-picking ability, no timing ability). — [RePEc](https://ideas.repec.org/a/bla/jfinan/v76y2021i5p2249-2305.html)
- [B] Ardia, Aymard & Cenesizoglu (arXiv 2024; Financial Markets & Portfolio Mgmt 2025). In 2016–2021, past retail imbalance no longer predicts weekly returns on large caps, and the long-short strategy is no longer profitable. Results are sensitive to the sample period and to how retail trades are identified. Battalio et al. (2023) found the BJZZ algorithm identifies under one-third of known retail trades. — [arXiv](https://www.arxiv.org/abs/2403.17095)
- [A] Welch, "The Wisdom of the Robinhood Crowd," J. Finance 77(3), 2022. Robinhood users added to holdings during the March 2020 crash, and the aggregate crowd portfolio had good timing and alpha from mid-2018 to mid-2020. — [NBER w27866](https://www.nber.org/papers/w27866); [RePEc](https://ideas.repec.org/a/bla/jfinan/v77y2022i3p1489-1527.html)

**COT commercials ("smart") vs. speculators ("dumb")**
- [B] Sanders, Irwin & Merrin: Granger tests find very little evidence that COT positions lead returns in 10 agricultural futures markets. Returns lead positions instead. Sanders, Boris & Manfredo found no predictive power of commercial or non-commercial positions for weekly energy futures returns. — [AgEcon Search](https://ageconsearch.umn.edu/record/18929/files/cp00sa01.pdf); [JARE 2009](https://ageconsearch.umn.edu/record/54547/files/JARE_Aug09__04R_pp276-296.pdf)
- [B] Other work finds short-horizon effects driven by hedging pressure and liquidity provision rather than skill:
  - Speculators trade momentum and hedgers trade contrarian.
  - Commodities heavily bought by speculators earn lower returns the following week.
  - These are attributed (per search snippets) to Kang, Rouwenhorst & Tang and to a 15-market study.
  - Source: [NBER conference paper](https://conference.nber.org/conf_papers/f69870/f69870.pdf)
- [A] JFQA ("Is There Smart Money?"): aggregate managed-money positions in the Disaggregated COT predict the cross-section of commodity-producer stock returns, with a delay. — [Cambridge JFQA](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/is-there-smart-money-how-information-in-the-commodity-futures-market-is-priced-into-the-crosssection-of-stock-returns-with-delay/1BE53A3150FC165F3A509BCBBC23A692)

### Inferences
- A "fade the dumb money" rule looks defensible only for **attention-driven, crowded, extreme** buying (top-of-list herding names, small trades, high-retail-share stocks) at horizons of 1–4 weeks. Fading broad retail flow is not supported and has had the wrong sign in some samples.
- **Labels matter more than the side of the trade.** "Dumb money" is not a stable trait of a group of accounts. What predicts underperformance is the attention-driven, crowded nature of a trade.
- In the user's setup, an account tracked because it performs poorly likely has negative expected returns partly because of costs and leverage. Fading it does not hand the opposite side those costs back as profit. The tradable edge from fading is likely much smaller than the bad account's losses.

### Gaps
- I found no peer-reviewed study testing a "fade the worst leaderboard accounts" strategy in crypto or prediction markets.
- I could not confirm which link maps to the Kang–Rouwenhorst–Tang finding. The attribution came from search snippets.

## 3. Copying congressional and insider trades: alpha after public disclosure and signal latency

### Takeaway
Insider trades (Form 4, filed within 2 business days) retain documented post-disclosure alpha when filtered to "opportunistic" trades. Congressional trades on average do not beat the market after the STOCK Act. The exception is a small-sample result for congressional leaders that survives using disclosure dates. More generally, published or widely broadcast signals decay; a lower-bound estimate is about one-third.

### Cited Findings
- [A] Cohen, Malloy & Pomorski, "Decoding Inside Information," J. Finance 67 (2012). A strategy using only "opportunistic" insider trades (stripping out routine trades, which are more than half of all trades) earns value-weighted abnormal returns of 82 bps/month. Routine trades carry no predictive power. — [NBER w16454](https://www.nber.org/papers/w16454); [HLS Forum](https://corpgov.law.harvard.edu/2012/02/03/decoding-inside-information)
- [B] Chen & Sacerdote, NBER WP 35041 (2026), all members of Congress and families, 2012–2023. Post-STOCK Act portfolios on average underperform or at best match benchmarks. Trades track professional recommendations and retail social-media sentiment rather than anticipating prices. The title is "Congressional Trades Resemble Uninformed Retail Trading." — [RePEc/IDEAS](https://ideas.repec.org/p/nbr/nberwo/35041.html); [NBER](https://www.nber.org/papers/w35041)
- [B] Wei & Zhou (1995–2021): congressional leaders' returns improve after they ascend to leadership, and alphas stay positive using public disclosure dates. Only 20 lawmakers trade both before and after ascension, so the sample is small. — [CEPR VoxEU column](https://cepr.org/voxeu/columns/political-power-and-profitable-trades-us-congress); [Fortune](https://fortune.com/2025/12/07/congress-stock-market-trades-leadership-outperformance-trading-ban-bill-discharge-petition/)
- [C] Commentary notes that the STOCK Act's up-to-45-day disclosure lag means copiers act late. — [EBC](https://www.ebc.com/forex/can-you-copy-congressional-stock-trades)
- [A] McLean & Pontiff, J. Finance 71(1), 2016: across 97 published predictors, returns fall after publication, with a lower-bound decline of about 32%. Trading volume and short interest rise in the affected stocks, consistent with arbitrage. — [CFA digest](https://rpc.cfainstitute.org/research/cfa-digest/2016/06/does-academic-research-destroy-stock-return-predictability-digest-summary); [Paper](https://www.gwern.net/doc/economics/2016-mclean.pdf)
- [A] Barber et al. Taiwan: most of the abnormal return around an informed trade occurs immediately after the trade (citing Coval, Hirshleifer & Shumway; Grinblatt, Keloharju & Linnainmaa). — [PDF](https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf)

### Inferences
- Signals broadcast to a Telegram channel are public and shared by many followers. By analogy to McLean–Pontiff, the edge should decay with audience size. For short-horizon perp or crypto trades, the latency from fill to alert to the user's execution likely consumes a large share of any edge (Taiwan evidence that alpha is front-loaded).
- **Content filters help more than identity filters.** The insider-trade literature shows that classifying trade *type* (opportunistic vs. routine) mattered more than simply copying *who* trades. The analogous step for tracked wallets is separating:
  - discretionary directional entries, from
  - hedges, rebalances, market-making and sub-account shuffles.

### Gaps
- I could not retrieve the Chen–Sacerdote point estimates or a dedicated study measuring the decay of congressional-trade alpha by days after disclosure.
- I found no study measuring the alpha half-life of on-chain whale-alert signals.

## 4. Crowd consensus / wisdom of crowds: what does aggregating many tracked traders add?

### Takeaway
Aggregation can help. Seeking Alpha crowd opinion predicted returns, and the Robinhood aggregate portfolio did well in 2018–2020. But crowds of unskilled, attention-driven traders herd into exactly the stocks that then underperform. Consensus adds value only when inputs are reasonably independent and skill-weighted. Correlated herding among the tracked accounts turns "consensus" into a crowding/fade indicator.

### Cited Findings
- [A] Chen, De, Hu & Hwang (RFS 2014): aggregate opinion in articles *and* reader comments predicted returns and earnings surprises, with predictability rising with holding period. Other studies of message boards and microblogs found much weaker links. — [Alpha Architect](https://alphaarchitect.com/2018/01/16/academic-research-insight-surprise-seeking-alpha-opinions-have-investment-value/); [RePEc](https://ideas.repec.org/a/oup/rfinst/v27y2014i5p1367-1403..html)
- [A] Welch (JF 2022): the aggregate Robinhood crowd portfolio had good timing and alpha from mid-2018 to mid-2020. — [NBER](https://www.nber.org/papers/w27866)
- [A] Barber, Huang, Odean & Schwarz (JF 2022): when the crowd converges on the same names (herding), returns are sharply negative (−4.7% over 20 days for top purchased). — [PDF](https://iimb.ac.in/sites/default/files/inline-files/attention-induced-trading.pdf)
- [B] Chen & Sacerdote (2026): congressional trade timing mostly tracks retail sentiment. A "consensus" of supposedly informed actors can simply echo public mood. — [IDEAS](https://ideas.repec.org/p/nbr/nberwo/35041.html)
- [C] Hyperdash: PnL rank and Sharpe rank barely overlap (7 of top 20). Which accounts are counted as "smart" changes the consensus materially. — [Hyperdash](https://hyperdash.com/blog/how-to-analyze-trader-performance-on-hyperliquid)

### Inferences
- **Practical design implications** for a cross-account trend view (all inferred):
  - weight each account by a shrunk, risk-adjusted skill estimate;
  - measure how correlated the accounts' positions are (high correlation means the effective number of independent opinions is small);
  - treat sudden, unanimous, attention-driven convergence as a crowding or reversal risk rather than a buy signal;
  - track *changes* in consensus (flows), not just levels.
- The two crowd results conflict: Welch found the Robinhood crowd portfolio did well, while Barber et al. found herding episodes did poorly. They reconcile through horizon and type: slow-moving aggregate holdings did fine, while short-horizon attention spikes did poorly.

### Gaps
- I found no peer-reviewed study of skill-weighted consensus among on-chain or perp traders.
- No direct test of consensus among leaderboard-tracked crypto accounts was found.

## 5. How to backtest and forward-test such signals properly

### Takeaway
Use point-in-time data, meaning the account list and signals as they were known at alert time, with no hindsight selection of "good" accounts. Charge realistic latency, slippage and fees. Correct for the many variants tried, using the deflated Sharpe ratio or the probability of backtest overfitting. Then paper-trade forward long enough that the minimum track record length is met. Expect the forward Sharpe to come in well below the backtest.

### Cited Findings
- [A/B] Bailey & López de Prado, "The Deflated Sharpe Ratio." It corrects for selection bias from multiple testing and for non-normal returns, and introduces minimum track record length and minimum backtest length. — [SSRN 2460551](https://papers.ssrn.com/abstract=2460551)
- [A] Bailey, Borwein, López de Prado & Zhu, "The Probability of Backtest Overfitting," J. Computational Finance (2017). Introduces PBO and the minimum backtest length (MinBTL). — [SSRN 2326253](https://papers.ssrn.com/abstract=2326253); [eScholarship](https://escholarship.org/content/qt2329p290/qt2329p290.pdf)
- [B] Bailey & López de Prado (Significance 2021): the maximum Sharpe ratio across many trials is biased upward, and the probabilistic Sharpe ratio tests significance under general conditions. — [Oxford Academic](https://academic.oup.com/jrssig/article/18/6/22/7038278)
- [B] MinTRL is the track length needed for an observed Sharpe ratio to differ from zero at a chosen confidence level. It differs from MinBTL, which accounts for multiple testing. — [arXiv 2608.23808](https://arxiv.org/pdf/2608.23808)
- [A] McLean & Pontiff: expect about 32% or more decay out of sample even for published predictors. — [CFA digest](https://rpc.cfainstitute.org/research/cfa-digest/2016/06/does-academic-research-destroy-stock-return-predictability-digest-summary)
- [A] Ardia et al. show retail-flow signals can disappear in a later sample and depend on how trades are classified. A walk-forward, sub-period check is therefore mandatory. — [arXiv](https://www.arxiv.org/abs/2403.17095)
- [A] Taiwan: only about 13% of day traders profit in a single year, yet under 1% have persistent skill. A single-year track record is a weak filter. — [PDF](https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf)

### Inferences
**Recommended protocol** (inferred from the sources above):
1. Log every alert with timestamps: fill time, alert time, the user's feasible execution time and price.
2. Evaluate at several horizons (1h, 1d, 1w, 1m) against a benchmark (BTC or the market) and a random-entry placebo.
3. Charge taker fees, funding, slippage scaled to order size, and alert-to-fill latency.
4. Split the sample by date (walk-forward). Report how many variants were tried, and compute the deflated Sharpe ratio or PBO.
5. Paper-trade forward for a pre-set period or number of trades without changing rules.

**Sample size, rough rule.** With weekly signals and a true annualized Sharpe ratio around 1, the standard error of an estimated Sharpe is about 1/√years, so several years would be needed to reject zero. This is my calculation, not from a cited source. Short tests can only rule out large edges; small edges cannot be confirmed quickly.

**Survivorship controls.** Include accounts that were tracked and later dropped from the Telegram/stupidmoney list. Rank accounts only on data available at the time.

### Gaps
- I did not retrieve exact formulas or worked examples for MinTRL/DSR from primary text. The report writer should cite the concepts, not specific numeric thresholds.
- I found no published latency/slippage benchmarks specific to Telegram-relayed crypto alerts.
