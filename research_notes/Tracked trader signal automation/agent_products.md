# Autonomous AI agent products (Dec 2026) for an unattended Telegram/stupidmoney.ai -> trend aggregation -> Robinhood pipeline

Research date: 2026-12-17. Many sources are secondary explainers; primary sources are marked. Info older than mid-2026 is flagged.

## Q1. What do the user's product names actually refer to?

### Takeaway
All four misheard names map to real late-2026 products: "Dot" = OpenAI **Dots** (Sept 29, 2026), "Muse" = Meta **Muse** (Sept 8, 2026), "Grokbot" = most likely xAI **Grok Automations** / Custom Skills / Grok Build (no product literally named "Grokbot" found), "Duet" = Google's former brand for Gemini; today's equivalent is the new **Gemini agent** ("Agent" tab, Dec 2026) plus Scheduled Actions. Anthropic's offering is Claude Code cloud **scheduled tasks** (formerly "routines"), Channels (Telegram), Cowork, and MCP connectors including an official Robinhood Trading MCP.

### Cited Findings
- OpenAI announced "dots", a personal agentic assistant powered by GPT-6 Astra, at DevDay; described as "always-on agents built to handle everything", pursuing user-set goals in the background; available that day in ChatGPT for Pro and Business Premium in eligible markets; launchable from Codex or ChatGPT — [TechCrunch, 2026-09-29](https://techcrunch.com/2026/09/29/openai-launches-dots-its-bubbly-agentic-avatar/)
- The older ChatGPT agent was removed from ChatGPT in early August 2026 (per Wikipedia; not verified against OpenAI) — [Wikipedia: OpenAI Operator](https://en.wikipedia.org/wiki/OpenAI_Operator) (via search summary)
- Meta "Muse": personal AI agent announced Sept 8, 2026, powered by the Muse Spark model; rolling out in the US on iOS, Android, muse.ai; reachable in WhatsApp — [Meta Newsroom (primary)](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)
- xAI launched Grok Automations on July 16, 2026 (scheduled/email-triggered tasks); Custom Skills May 26, 2026; Grok Build terminal agent beta May 25, 2026 — [allthings-elon](https://www.allthings-elon.com/articles/xai-grok-automations-scheduled-tasks-email-triggers-2026); [Wikipedia: Grok Build](https://en.wikipedia.org/wiki/Grok_Build) (via search summary)
- Google launched a new Gemini agent via an "Agent" tab in the Gemini app (article dated Dec 14, 2026), free, US/Canada/Australia/South Korea; a business Gemini agent and "minis" launched worldwide the week before — [Gizmodo](https://gizmodo.com/googles-new-gemini-agent-turns-its-suite-of-apps-into-one-continuous-conversation-2000852562)
- A Yahoo piece (~Oct 2026) reports Google moving its background agent "Spark" into chat as "Task" alongside Scheduled Actions, able to start on events rather than only at a time — [Yahoo Tech (search snippet only; fetch returned 403)](https://tech.yahoo.com/ai/gemini/articles/google-renaming-gemini-again-heres-210013938.html)
- Anthropic: cloud scheduled tasks ("formerly routines") are saved Claude Code configs (prompt + repos + connectors) running on Anthropic cloud on a schedule, API call, or GitHub event — [Claude Code docs (primary)](https://code.claude.com/docs/en/web-scheduled-tasks)

### Inferences
- "Duet" almost certainly refers to Duet AI (Google Workspace's 2023 brand, renamed Gemini in 2024 — older info from training knowledge, not re-verified here). The relevant 2026 product is the Gemini agent.
- "Grokbot" is not a product name I could find; treat as "Grok with Automations/Skills" or Grok as a Robinhood MCP client.

### Gaps
- Could not verify an official OpenAI help-center page for Dots directly (details come from DataCamp/TechCrunch/Forbes). GPT-6 Astra name appears in TechCrunch and DataCamp.
- Google "Spark"/"Task" naming only seen in a search snippet; unverified.

## Q2. Can each run unattended on a schedule or event trigger? Minimum interval? Persistent connection (e.g., listening to Telegram)?

### Takeaway
None of the consumer agents (Dots, Muse, Gemini agent, Grok Automations) offers a documented sub-hourly, always-listening Telegram trigger. Claude has the most explicit, documented automation surface: hourly-minimum cron, plus an HTTP API trigger (up to 30 fires/hour/task) that an external Telegram listener can call — the only option here that gives near-real-time event-driven runs, at the cost of hosting a small listener yourself. Claude Code "Channels" provides an official Telegram plugin, but it is a chat bridge into a running local session, not a channel-feed reader.

### Cited Findings
**Anthropic Claude (primary docs)**
- Triggers: schedule (hourly/nightly/weekly or one-off), API (POST to `/fire` with bearer token, optional `text` payload), GitHub events — [Claude Code docs](https://code.claude.com/docs/en/web-scheduled-tasks)
- "Expressions that run more often than once per hour are rejected." Runs scheduled exactly on the hour can start several minutes late — [Claude Code docs](https://code.claude.com/docs/en/web-scheduled-tasks)
- Limits: 100 scheduled runs/hour per account; Run now + API fires 30/hour per task; API fires 100/hour per account — [Claude Code docs](https://code.claude.com/docs/en/web-scheduled-tasks)
- Plans: Pro, Max, Ultra, Team, Enterprise; feature is research preview (GA in claude.ai chat/Cowork for some Enterprise setups) — [Claude Code docs](https://code.claude.com/docs/en/web-scheduled-tasks)
- API fire `text` arrives wrapped as untrusted data; prompt must opt in to act on it; `/fire` endpoint ships under beta header `experimental-cc-routine-2026-04-01` — [Claude Code docs](https://code.claude.com/docs/en/web-scheduled-tasks)
- Cloud runs start in auto mode (a classifier approves/blocks actions); repeated blocks cause the run to stop and wait for a human answer — [Claude Code docs](https://code.claude.com/docs/en/web-scheduled-tasks)
- Third-party: cloud runs on hourly cadence may start up to 30 min late; local Desktop scheduled tasks and `/loop` can go down to 1 minute but need your machine on — [Reinventing.ai](https://www.reinventing.ai/blog/claude-code-scheduled-tasks); [Fastero](https://fastero.com/blog/claude-code-routines) (via search summary)
- Claude Code Channels: official Telegram plugin (`telegram@claude-plugins-official`), BotFather bot token, launch with `--channels`; bot only replies while the channel/session is active; research preview (third-party says shipped Mar 20, 2026) — [Claude Code docs: channels](https://code.claude.com/docs/en/channels); [DEV Community](https://dev.to/alanwest/claude-code-channels-control-your-ai-coding-agent-from-telegram-2b0n)
- First-hand observation in this session's environment: the scheduler tool description states "Minimum interval is normally hourly (some projects allow shorter)".

**OpenAI Dots**
- Dots keep working between conversations; users can schedule work and manage runs in a "Scheduled" tab; example triggers are events like new data arriving; each dot has its own cloud computer and browser — [DataCamp](https://www.datacamp.com/blog/openai-dots)
- "Proactive research" in the background is limited to read-only tools (cannot send messages, change app content, or control a browser/computer) — [DataCamp](https://www.datacamp.com/blog/openai-dots)
- No public API for dots announced; setup is desktop only — [DataCamp](https://www.datacamp.com/blog/openai-dots)

**Meta Muse**
- Keeps working on longer tasks after the app is closed; returns when something changes or it needs approval; runs in a dedicated "Muse Secure VM"; a "Sentinel" agent must approve anything reaching the internet — [Meta Newsroom](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)

**xAI Grok**
- Automations: once, daily, weekday, weekly, monthly, yearly at a chosen time; email triggers SuperGrok-only; each run opens a new conversation — [allthings-elon](https://www.allthings-elon.com/articles/xai-grok-automations-scheduled-tasks-email-triggers-2026); [aitoolhunt (via search)](https://aitoolhunt.co/blog/grok-automations-scheduled-email-tasks-2026)

**Google Gemini**
- New Gemini agent is "always-on", "stays quiet unless something is worth the nudge"; Google advises "Supervise closely, interrupt when needed" — [Gizmodo](https://gizmodo.com/googles-new-gemini-agent-turns-its-suite-of-apps-into-one-continuous-conversation-2000852562)
- Scheduled Actions (launched June 2025, older info): up to 10 active; runs "within an hour" of scheduled time; Google AI Pro/Ultra and qualifying Workspace plans — [Google blog](https://blog.google/products-and-platforms/products/gemini/scheduled-actions-gemini-app/) (via search summary)

### Inferences
- Grok Automations' finest documented cadence is daily, too coarse for trade signals. Gemini Scheduled Actions' "within an hour" jitter is also too coarse.
- Dots' read-only proactive mode plus scheduled runs could poll a website, but without a public API or documented interval it cannot be engineered precisely.
- For Telegram, every option needs either (a) a bot added to the channel (needs admin rights in a channel you don't own — often impossible), or (b) a user-account client (Telethon/MTProto) running on an always-on host. The hosted agents don't provide (b); a tiny self-hosted listener calling Claude's `/fire` API (or just doing the work itself) is the practical design.

### Gaps
- No documented minimum interval found for Dots, Muse, or Gemini agent triggers.
- No evidence any of these consumer agents can read a Telegram channel natively.

## Q3. Tool/connector access to Telegram, web, and Robinhood; can it place trades; what gates exist?

### Takeaway
Robinhood's official Trading MCP (`https://agent.robinhood.com/mcp/trading`) explicitly supports Claude Code, Claude Desktop, ChatGPT, Codex, Cursor and Grok (plus Perplexity, OpenClaw, Replit, AWS Quick, Poke). Trades are confined to a separate "Robinhood Agentic" account; reads cover all accounts. Meta Muse and Gemini agent are not listed and both require confirmation for purchases. Claude Code cloud tasks are the only listed client with a documented unattended scheduler that can include MCP connectors with write access.

### Cited Findings
- Robinhood official: supported clients Claude Code, Claude Desktop, ChatGPT, Codex, Codex CLI, Cursor, Grok; others Perplexity, OpenClaw, Replit, AWS Quick, Poke, any localhost; trades only in a dedicated "Robinhood Agentic" (MCP) self-directed account funded separately; read access to all accounts; tools cover account/portfolio, watchlist, market data, equities, options, crypto — [Robinhood Support (primary)](https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/)
- Robinhood: if you tell the agent to act without asking, it can place trades without confirmation; user is "ultimately responsible"; agents can misread instructions, act on outdated info; strategies "may be hard to monitor or stop in real time" — [Robinhood Support](https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/)
- Third-party: Trading MCP launched May 27, 2026; trade approvals are off by default for outside agents; Claude Free allows only 1 custom connector — [boxmining](https://boxmining.com/news/connect-ai-robinhood-mcp-agentic-trading/); [coil.trade](https://coil.trade/guides/robinhood-agentic-trading-setup) (via search summary; verify)
- First-hand observation: this session's Robinhood connector exposes tools including `place_equity_order`, `review_equity_order`, `get_trade_approval_setting`, `get_trade_approvals`, `decline_trade_approval`, and `get_politician_trades` — indicating a Robinhood-side trade-approval queue exists.
- Claude cloud scheduled tasks include all connected MCP connectors by default, "including writes"; connector actions appear as you — [Claude Code docs](https://code.claude.com/docs/en/web-scheduled-tasks)
- Dots: 4,000+ apps via OpenAI plugin ecosystem; Custom Rules per action: act without asking / act if pre-approved / ask first / hand off; Auto-review on actions affecting accounts cannot be disabled; sensitive tasks always stay with the user — [DataCamp](https://www.datacamp.com/blog/openai-dots)
- Muse: checkout via Stripe Link one-time cards; "checks with the user before sensitive actions like sending an email or making a purchase"; connects to apps the user chooses; no Telegram or developer API mentioned — [Meta Newsroom](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)
- Gemini agent: Gmail/Calendar connectors; prompts for confirmation before sensitive actions like purchases — [Gizmodo](https://gizmodo.com/googles-new-gemini-agent-turns-its-suite-of-apps-into-one-continuous-conversation-2000852562)
- Grok Automations connectors: Slack, Google Workspace, GitHub, Airtable, Salesforce; no financial actions described — [allthings-elon](https://www.allthings-elon.com/articles/xai-grok-automations-scheduled-tasks-email-triggers-2026)

### Inferences
- Even where Robinhood allows no-confirmation trades, Dots' non-disableable Auto-review and Muse/Gemini purchase confirmations make them poor fits for fully unattended trading; they fit "aggregate and notify, human taps approve".
- Since the user wants trends, not copy-trading, a human-in-the-loop approval step (Robinhood trade approvals ON) costs little and is strongly advisable.

### Gaps
- Could not confirm whether Grok's consumer Automations can call the Robinhood MCP unattended (Robinhood lists "Grok" as a client, likely Grok Build/API).
- Robinhood order-size/rate limits for agent accounts not published.

## Q4. Pricing, reliability, failure modes, and policies on automated financial transactions

### Takeaway
Claude: Pro/Max/Ultra/Team/Enterprise, research preview, hourly floor, documented failure states. Dots: included on Pro (~$200/mo, price not re-verified) and Business Premium; usage terms after first month unpublished; no API. Muse: free tier plus unpriced subscriptions; US only. Gemini agent: free; limited regions. Grok: scheduling free; SuperGrok $30/mo for email triggers. OpenAI's usage policy treats automating high-stakes financial decisions without human review as restricted.

### Cited Findings
- Claude failure modes: runs can be skipped at concurrency limits, stop on usage limits, or "Succeeded" while blocked network requests/missing connector tools appear only in transcript; webhook events beyond caps are dropped — [Claude Code docs](https://code.claude.com/docs/en/web-scheduled-tasks)
- Dots: first dot at no extra cost on Pro and Business Premium; Pro unavailable in EEA/Switzerland/UK; background work draws on allowance, uncounted first month, later terms unpublished; monitoring can pause a dot; no independent evaluation at launch — [DataCamp](https://www.datacamp.com/blog/openai-dots); one source frames it as "$100" — [findskill.ai](https://findskill.ai/blog/openai-dots-always-on-agents-explained-2026/) (title only, unverified; conflicts possible)
- Muse: "Free for most of what people need, with subscription plans" (no prices) — [Meta Newsroom](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)
- Gemini agent free at launch — [Gizmodo](https://gizmodo.com/googles-new-gemini-agent-turns-its-suite-of-apps-into-one-continuous-conversation-2000852562)
- SuperGrok $30/month or $300/year; scheduling free for all — [allthings-elon](https://www.allthings-elon.com/articles/xai-grok-automations-scheduled-tasks-email-triggers-2026)
- OpenAI usage policies list automating high-stakes decisions in sensitive areas (incl. financial activities and credit) without human review as restricted; a version effective Nov 20, 2026 lists financial activities among consequential areas — [OpenAI usage policies](https://openai.com/policies/usage-policies/) (via search summary; not fetched)
- Robinhood disclaims responsibility for agent-generated losses — [Robinhood Support](https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/)

### Inferences
- Ranking for this use case (unattended monitor + trend aggregation + optional Robinhood execution): 1) Claude (cloud scheduled task hourly, or API-triggered by a self-hosted Telegram listener; official Robinhood MCP; Telegram channel plugin) 2) OpenAI Dots/Codex (Robinhood-supported, strong browser, but gated approvals, no API, opaque limits) 3) Grok (Robinhood-listed, but daily-granularity consumer automations) 4) Gemini agent and Meta Muse (consumer life-admin agents, purchase confirmations, no Robinhood/Telegram path).
- Regardless of agent, the most reliable architecture is deterministic code for ingestion (Telegram MTProto client or stupidmoney.ai scraping/API) + LLM only for summarizing trends + human-approved orders.

### Gaps
- Did not fetch Anthropic's Acceptable Use Policy on automated financial actions; did not verify Meta/Google/xAI policy text on trading.
- stupidmoney.ai terms/API not researched here (out of scope).
- No independent reliability benchmarks found for any of these agents running long-lived unattended jobs.
