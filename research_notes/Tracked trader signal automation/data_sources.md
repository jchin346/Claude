# Data ingestion: stupidmoney.ai and reading Telegram channels (as of Dec 2026)

## What is stupidmoney.ai, what does it track, and how is its data accessible?

### Takeaway
stupidmoney.ai is a free (for now) Hyperliquid analytics "terminal." It sorts Hyperliquid traders into "smart money" (consistent winners) and "stupid money" (consistent losers), and shows their aggregate long/short positioning per asset, covering crypto plus "tradfi" (stock perps). It has no public API yet: an "API & MCP" doc is listed as "Coming December 2026." Its Terms explicitly ban scraping or AI-agent access without written permission, and it says it may serve fake "decoy" data to automated clients. Its Telegram outputs are the sanctioned access paths: a public alerts channel and a group bot. Each alert contains the trader's raw Hyperliquid wallet address, and Hyperliquid's own API exposes that wallet's data publicly.

### Cited Findings
**What it is and what it tracks**
- Homepage: "AI-powered data aggregation for the average trader," using "hyperliquid and other exchange sources for data." It shows aggregate long/short positions of "smart money" ("the traders who keep winning") vs "stupid money" ("the traders who keep losing"), a per-asset "gap" between the two, and 24h change. It has crypto and "tradfi" tabs. Polymarket, congressional trades and stock brokerages are not mentioned — [stupidmoney.ai](https://stupidmoney.ai)
- Docs overview: it tracks "the positions and trades of thousands of traders" on Hyperliquid and sorts them by how consistently profitable or losing they are. No thresholds, PnL definition or lookback window are published — [stupidmoney.ai/docs](https://www.stupidmoney.ai/docs)
- The bot docs say "Stocks work too, e.g., `sm nvda`". This points to Hyperliquid HIP-3 stock perps (see the Robinhood section) — [stupidmoney.ai/docs/bot](https://www.stupidmoney.ai/docs/bot)
- Other site pages include a social/pump.fun trader tracker (/social) and a live alerts/trades/liquidations page (/live). Alerts carry a disclaimer that they are automated reports of public Hyperliquid data and not advice — [search results listing stupidmoney.ai/social and /live](https://www.stupidmoney.ai/live)
- A third-party Substack note mentions a v2.5 release that added a quant page and coverage of 150+ assets. This is secondary and was not verified on the site — [Chung Daily Note 2026/11/23](https://chungdailynote.substack.com/p/chung-daily-note-20261123)
- Trader tiers seen in the alerts and bot settings: "GENIUS" and "SMART" labels. The bot's default alert filter is "Traders: Genius" — [t.me/s/stupidmoneyalerts](https://t.me/s/stupidmoneyalerts); [docs/bot](https://www.stupidmoney.ai/docs/bot)

**Access methods**
- API, webhooks and export: none are available today. The docs list "API & MCP" under "Coming December 2026" — [stupidmoney.ai/docs](https://www.stupidmoney.ai/docs); [docs/bot](https://www.stupidmoney.ai/docs/bot)
- Pricing: "free for a limited time: sign up today and get full access to everything"; the docs add "Free; everyone sees every page" — [stupidmoney.ai](https://stupidmoney.ai); [docs](https://www.stupidmoney.ai/docs)
- Telegram presence:
  - @stupidmoneyalerts is a live channel posting "the big smart and stupid money trades as they happen, with the chart."
  - @stupidmoneyio carries dev updates.
  - @stupidmoneyai is a group bot.

  Source: [stupidmoney.ai](https://stupidmoney.ai)
- The alerts channel is public, with a web preview at t.me/s/stupidmoneyalerts, about 534 subscribers and around 8,790 posts at fetch time. Each post contains:
  - a tier label (GENIUS/SMART)
  - the action (Opened), coin, side, notional size, leverage, entry and liquidation price
  - a link to the trader's stupidmoney.ai profile, which embeds the 0x wallet address

  Example from fetch: "GENIUS opened BTC SHORT $1.62M 20x", wallet 0xecb63caa…2b00. The extracted price figures looked garbled, so treat the numbers in that example as unreliable. Source: [t.me/s/stupidmoneyalerts](https://t.me/s/stupidmoneyalerts)
- Group bot, launched in Update 1 on 27 Nov 2026 — [docs/updates/1](https://www.stupidmoney.ai/docs/updates/1); [docs/bot](https://www.stupidmoney.ai/docs/bot)
  - **Commands:** `sm btc 4h` (charts with smart/stupid entries and liquidation clusters), `$BTC` coin card, `/smart btc`, `/top btc` (top positions), `/changes btc 4h`, `/price`, `/gainers`, `/losers`, `sm heatmap 4h`.
  - **Alert setup:** alerts start off, and a group admin must tap "Turn on alerts". Admins configure them through `/settings`.
  - **Default alert settings:** Frequency Low (3/day), Traders Genius, Size $5M+, Coins All, Side Both, Leverage Any.
  - **Fair use:** 1 picture per person every 5 s; 6 per minute per group; new groups get 30 requests a day until approved.
  - **Cost:** free, no sign-up.

**Terms of service** ("last updated 10 Nov 2026") — [stupidmoney.ai/terms](https://www.stupidmoney.ai/terms)
- §8.1 bans anyone from "access, collect, copy, scrape, crawl, index, cache or extract the service or its data by any automated means (bots, scripts, crawlers, headless browsers, AI agents or similar)" without written permission. It also bars using "our APIs outside our own pages" and getting around rate limits or bot detection.
- §8.2–8.4: requests judged automated "may be served altered, delayed, watermarked or entirely fictitious" data, and the violator has no claim over that decoy data.
- §8.1 forbids using the data to "build, train, test or improve any machine-learning model" and to "resell, republish, redistribute or frame it." Use is limited to "personal, non-commercial" purposes.
- §9.1: public blockchain data "belongs to no one." Database rights cover the service's compilation of it.

**Comparable services with real APIs** (for the "similar services" fallback)
- CoinMarketMan HyperTracker API (base `ht-api.coinmarketman.com/api/external`) — [CoinMarketMan blog](https://coinmarketman.com/blog/hyperliquid-analytics-api-smart-money-cohort-data--en/)
  - **Cohorts:** 16 in total. 8 are by equity and 8 by all-time PnL, with segments such as `pnl_top` and `pnl_bottom`. The PnL top vs bottom split is effectively the same "smart vs stupid" split.
  - **Endpoints:** `/cohort/metrics`, `/cohort/bias`, `/leaderboard`, `/fills` (6+ months), `/liquidation-risk`.
  - **Refresh rate:** every 5 minutes.
  - **Pricing and limits:** free tier at 100 requests a day; Flow tier at $799/mo includes webhooks.
- OAK Research ranks the Hyperliquid smart-money cohort daily — [OAK Research](https://oakresearch.io/en/hyperliquid/smart-money)
- Nansen covers Hyperliquid smart money and warns that the labels reflect past performance and are "context" rather than copy signals — [Nansen guide](https://nansen.ai/post/how-to-trade-hyperliquid-perps-with-smart-money-data)
- HyperDash offers Hyperliquid analytics and AI-trading guides — [HyperDash](https://hyperdash.com/learn/trade-smarter-on-hyperliquid-with-ai)
- Buildix aggregates the top ~100 wallets' positioning — [Buildix](https://www.buildix.trade/blog/hyperliquid-smart-money-positioning-api-long-short-ratio-real-time)
- Hyperliquid's own info API takes a POST to `https://api.hyperliquid.xyz/info` with no auth parameters. `userFills` returns up to 2,000 recent fills per wallet, and `userFillsByTime` can reach the 10,000 most recent fills. The docs page has no leaderboard endpoint — [Hyperliquid docs](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint)

### Inferences
- The cleanest ToS-compliant data path has three steps:
  1. Read the public @stupidmoneyalerts channel as a normal subscriber, or use the official group bot.
  2. Extract the wallet addresses that appear in the alerts.
  3. Pull those wallets' positions and fills directly from Hyperliquid's public API.

  This builds the user's own cross-account trend view from public blockchain data, which the ToS says "belongs to no one," and avoids scraping stupidmoney.ai. Automatically parsing their Telegram channel is still arguably "extracting the service's data by automated means" under §8.1. It is a grey area for personal use and it would be prudent to ask them for written permission. Reproducing their aggregate smart/stupid metrics by scraping the website is clearly prohibited, and the decoy-data clause makes scraped output untrustworthy.
- The Dec 2026 "API & MCP" release, if it ships, would be the best path. An MCP server would plug straight into Claude or other agents. Watch @stupidmoneyio for the launch.
- A $5M+ default alert size and a "Low (3/day)" frequency mean the bot's alerts are sparse. The channel posts many more alerts, including $300K-size ones.

### Gaps
- No published methodology for the smart/stupid/genius tiers: thresholds, lookback, and whether PnL is realized or unrealized.
- No confirmation of what "other exchange sources" are, or of the full tradfi asset list.
- Not verified whether the API/MCP actually launched in Dec 2026, or what it will cost.
- Not found: whether stupidmoney grants written permission for personal automation.

## Are the tracked assets tradable on Robinhood?

### Takeaway
Only partly. stupidmoney tracks Hyperliquid perpetual futures, which are leveraged and settle in USDC. Robinhood US cannot replicate perps or the 10–40x leverage, but many of the underlying assets are tradable there: spot crypto such as BTC, ETH, SOL, XRP and HYPE, and the real US stocks behind HIP-3 stock perps (NVDA, TSLA, AAPL and others). Short signals would need options (puts) or would have to be skipped, since crypto can't be shorted on Robinhood.

### Cited Findings
- HIP-3 lets third parties list stock, index and commodity perps on Hyperliquid — [Nansen HIP-3](https://nansen.ai/post/what-is-hip-3-hyperliquid); [HyperDash list](https://hyperdash.com/learn/hyperliquid-stocks-and-commodities)
  - trade[XYZ] dominates, with about 90% of HIP-3 volume, and won the TSLA, NVDA, AAPL, META and MSFT tickers — [Spartan Group](https://www.spartangroup.io/insights/tokenized-equities-and-hip-3-bringing-stocks-onchain)
  - Markets are named with a prefix, for example `xyz:NVDA` — [HyperDash list](https://hyperdash.com/learn/hyperliquid-stocks-and-commodities)
  - Positions are contracts that follow the share price through an oracle and settle in USDC; you don't hold the shares — [HyperDash list](https://hyperdash.com/learn/hyperliquid-stocks-and-commodities)
- HIP-3 grew to nearly 50% of Hyperliquid perp volume by July 2026. Off-hours prices rely on oracle and funding mechanics — [The Block](https://www.theblock.co/post/408064)
- Robinhood listed HYPE for spot trading for eligible US customers on 23 Oct 2025 — [Cryptonomist](https://en.cryptonomist.ch/2025/10/23/hype-by-hyperliquid-is-now-listed-on-robinhood/)
- Robinhood Canada publishes a HYPE asset statement — [Robinhood CA](https://robinhood.com/ca/en/support/articles/crypto-asset-statements-hype/)
- Bot docs confirm stock tickers work (`sm nvda`) — [docs/bot](https://www.stupidmoney.ai/docs/bot)

### Inferences
- The signal maps to Robinhood as a direction and conviction indicator, not a trade copy:
  - smart-money net long on NVDA can map to NVDA stock or calls
  - smart-money net short can map to puts, or to no action
  - crypto-only perps (ZEC, small caps) may have no Robinhood equivalent
- The "smart vs stupid gap" is a sentiment or positioning metric. It fits "trend across accounts" analysis, as the user intends, better than per-trade copying.

### Gaps
- HYPE and each altcoin's current (Dec 2026) Robinhood US availability was not verified. The coordinator can check with the Robinhood MCP tools (`get_currency_pairs`, `get_equity_tradability`).

## How can a Telegram channel the user subscribes to (but doesn't administer) be read in a ToS-compliant way?

### Takeaway
The Bot API cannot read a channel unless the bot is added to it, and adding a bot to a channel requires the channel owner to make it an admin. Bots also never see other bots' messages. The only way to read @stupidmoneyalerts automatically without the owner's cooperation is an MTProto user client (Telethon, Pyrogram/Kurigram, TDLib) logged into the user's own account. Telegram allows these clients under its API Terms, but such accounts are "under observation." The session string grants full account access. No-code tools (n8n, Zapier, Make, IFTTT) use the Bot API, so they can't read a channel you don't admin.

### Cited Findings
**Bot API**
- "bots will not be able to see messages from other bots regardless of mode." Bots receive "All messages from channels where they are a member." Rate guidance is about 1 msg/s per chat and about 30 msg/s bulk — [Telegram Bots FAQ](https://core.telegram.org/bots/faq)
- n8n's Telegram Trigger is Bot-API-only. The bot must be in the channel (in practice as admin), and the "Channel Post" event must be selected because channels send `channel_post` rather than `message`. Public channels almost never allow adding your bot. Telethon/Pyrogram can listen without being added, but n8n has no native userbot trigger — [n8n community feature request](https://community.n8n.io/t/add-support-for-triggering-telegram-workflows-from-specific-channels/223566); [n8n Agents thread](https://community.n8n.io/t/new-agents-mode-telegram-integration-doesn-t-receive-messages-from-groups-channels-works-in-private-chat/320153); [n8n Telegram Trigger docs](https://docs.n8n.io/integrations/builtin/trigger-nodes/n8n-nodes-base.telegramtrigger)
- Implication for the stupidmoney group bot: if the user adds @stupidmoneyai to their own group and also adds their own bot, their bot still cannot see @stupidmoneyai's alert messages (the bot-to-bot rule) — [Telegram Bots FAQ](https://core.telegram.org/bots/faq)

**MTProto user clients**
- **Getting credentials:** log in at my.telegram.org, then "API development tools," to get an `api_id`/`api_hash`. There is one api_id per phone number — [Telegram: obtaining api_id](https://core.telegram.org/api/obtaining_api_id)
- **Ban and monitoring risk** — [Telegram: obtaining api_id](https://core.telegram.org/api/obtaining_api_id)
  - Accounts using unofficial API clients are automatically placed "under observation."
  - Flooding or spam, or faking subscribers or views, means a permanent ban.
  - Wrongly banned users can appeal to recover@telegram.org.
- **API Terms** — [Telegram API Terms](https://core.telegram.org/api/terms)
  - §2.1: you must obtain your own api_id.
  - §1.4: no interfering with basic functionality, no "making actions on behalf of the user without the user's knowledge and consent," and no "ghost mode" read-status tampering.
  - §1.5: no using Telegram-sourced data to train AI/ML.
  - §4: violators are notified, then API access is cut after 10 days.
  - Reading channels you're subscribed to, for your own consumption, isn't prohibited.
- **Telethon FAQ** — [Telethon FAQ](https://docs.telethon.dev/en/stable/quick-references/faq.html)
  - Any third-party library can get accounts limited.
  - Don't make many requests quickly.
  - Use well-established accounts, not new ones.
  - VoIP numbers may be banned.
  - Handle `FloodWaitError` by sleeping `e.seconds`.
  - Don't reuse a session in two places.
- **Session security:** "Anyone with this string can use it to login into your account and do anything they want to." A leaked StringSession is like leaking the `.session` file, but easier — [Telethon sessions docs](https://docs.telethon.dev/en/stable/concepts/sessions.html)

### Inferences
**Recommended pattern**
- Run a passive Telethon or Pyrogram listener, with an `events.NewMessage(chats='stupidmoneyalerts')` handler, on the user's established personal account (or a dedicated secondary account on a real SIM number).
- Keep it read-only: no sending, no joining many chats, no history scraping loops. Store the session in a secrets manager or an encrypted file, never in git or env logs.
- Parse each post into structured JSON (tier, coin, side, size, leverage, wallet) and push it to the analysis agent through a webhook or queue.
- Latency is push-based and near-real-time, within seconds of the post. Flood-wait risk is negligible for a passive listener.

**Alternatives**
- **Polling the public web preview** (t.me/s/stupidmoneyalerts) needs no login, so there is no account risk. However, it is HTML scraping: brittle, polling-based (minute-level latency), and it falls squarely under stupidmoney's §8.1 anti-scraping clause.
- **Auto-forward bots** (third-party "forwarder" services) are themselves userbots that need your session or login. That hands full account access to a third party, so they are not recommended.
- **Skipping Telegram entirely:** subscribe to Hyperliquid's websocket or poll the info API for the specific wallets surfaced in alerts. There is no Telegram risk and it is fully public data. The cost is that you must maintain the wallet list yourself; it can be seeded from alerts read manually or by a userbot.

**Hosting**
- A long-running listener needs a persistent process. A small VPS (Hetzner, DigitalOcean, about $4–6/mo), a Raspberry Pi, or an always-on container all work.
- Serverless or cloud functions are a poor fit for MTProto listeners, which need persistent connections, though they suit the Hyperliquid polling path.

**Reliability**
- Telethon auto-reconnects.
- Add a supervisor (systemd or Docker restart policy).
- Add a catch-up on restart: fetch the last N messages via `iter_messages` and de-duplicate by message id.

### Gaps
- No primary source found that gives specific Telegram userbot ban rates, or that says Telegram explicitly endorses or condones read-only userbots. The evidence is limited to "under observation" plus the ToS above.
- Zapier, Make and IFTTT Telegram docs were not fetched individually. The conclusion that they cannot read non-admin channels is inferred from their being Bot-API based, as the n8n sources show.
- Pyrogram's maintenance status (it was archived; Kurigram is a maintained fork) was not verified with a fetched source in this pass.
