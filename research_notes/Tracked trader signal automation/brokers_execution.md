# Automated (no-human-in-the-loop) trade execution: Robinhood and alternatives (as of Dec 17, 2026)

## Robinhood: official APIs, the Trading MCP / agentic trading, trade approvals, and the stance on unofficial access

### Takeaway
Robinhood now officially supports AI agents (Claude, ChatGPT, Grok, Cursor, etc.) trading stocks, options and crypto through its hosted Trading MCP server, but only inside a separate, dedicated "Agentic"/MCP account. Trade approvals (each agent order needs your tap in the app) can be turned off only by the customer in the app, at which point the agent can place eligible orders with no per-order confirmation. A separate official Crypto Trading API (key-based, since 2024) exists for crypto-only scripts. The customer agreement bars using Robinhood's API/MCP package without express consent and lets Robinhood restrict accounts at its discretion, so unofficial reverse-engineered libraries (robin_stocks etc.) are an unnecessary risk now that an official agent path exists.

### Cited Findings
**Agentic trading / Trading MCP**
- Robinhood announced "Robinhood is now open to agents" on May 27, 2026 — [Robinhood newsroom](https://robinhood.com/us/en/newsroom/robinhood-is-now-open-to-agents/)
- External agents connect via the Trading MCP; setup command given as `claude mcp add robinhood-trading --transport http https://agent.robinhood.com/mcp/trading`; trading with an external agent requires opening a dedicated Robinhood MCP account — [Robinhood: Onboarding an external agent](https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/)
- Named supported platforms: Claude Code, Claude Desktop, ChatGPT, Codex, Codex CLI, Cursor, Grok; also Perplexity, OpenClaw, Replit, AWS Quick, Poke, and "any localhost platform"; others require contacting support — [Robinhood: Agentic Trading overview](https://robinhood.com/us/en/support/articles/agentic-trading-overview/)
- The MCP account is a self-directed individual investing account; counts toward the 10-account limit; requires a primary individual account in good standing; agent can only trade funds deposited into that account; P&L tracked separately. Agent has read access to all your Robinhood accounts (positions, balances, transactions, account numbers) — [Agentic Trading overview](https://robinhood.com/us/en/support/articles/agentic-trading-overview/)
- Two flavors: "Robinhood Agents" built inside the app (you pick the LLM, set instructions and limits) vs. external agents via the Trading MCP. You can pause an agent's automations or disconnect it at any time — [Robinhood Learn: Getting started with agentic trading](https://robinhood.com/us/en/learn/articles/getting-started-with-agentic-trading/)
- Engineering details: gateway is a Go MCP server with ~90 tools (quotes, positions, orders, watchlists, scanners, historicals, later options, crypto, fundamentals); OAuth with agent-registered clients; every write call does a live, uncached authorization check that the agent may trade that specific account; agents have write access only to agentic accounts; funding, moving cash to/from margin, and changing option eligibility are reserved to the human in the app; agentic orders are tagged and routed on a separate path; idempotency key (`ref_id`) prevents double-fills on retries; cost-weighted per-tool/per-user rate limits; five runtime kill switches/denylists (disabling agents does not disable human trading). The post does not address prompt injection. Scale (Nov 2026): 200,000+ agentic accounts, 30M+ tool calls/day, >$1B equity notional traded — [Robinhood engineering blog, Dec 3, 2026](https://robinhood.com/us/en/careers/blog/the-day-we-let-agents-trade/)

**Trade approvals (what an agent can do without approval)**
- With approvals on, "your agent cannot place an order until you approve it"; you can turn approvals off so the agent places orders without per-order confirmation — [Getting started with agentic trading](https://robinhood.com/us/en/learn/articles/getting-started-with-agentic-trading/)
- Search-result summary of Robinhood pages: approvals are on by default; with approvals off the agent can place eligible trades without per-order confirmation, but "certain trades may still require your approval even when trade approvals are turned off" — [Robinhood agents overview](https://robinhood.com/us/en/support/articles/robinhood-agents-overview/) (not fetched directly; the fetched Learn and overview pages do not state the default — treat "on by default" as likely but lightly verified)
- The live Robinhood MCP tool definitions (inspected in this session, schemas only; no tools called): `get_trade_approval_setting` says "Only the customer can change this setting, in the Robinhood app; no tool here turns it on or off" and "Only agentic accounts have this setting." `place_equity_order` "Place[s] a real equity order with real money," requires an `agentic_allowed=true` account, and when review returns `customer_approval_required: true` the call "does not place the order: it goes to the customer to approve or decline in the Robinhood app." `decline_trade_approval`: "The agent can only decline; approving a trade is done by the customer in the Robinhood app." Pending approvals "expire on their own." — Robinhood Trading MCP tool schemas (agent.robinhood.com/mcp/trading), observed Dec 17, 2026
- Other order rules from the same tool schema: fractional and dollar-amount orders must be market/GFD/regular hours; extended and 24-hour sessions accept limit orders only; tool explicitly says never to substitute a default quantity — Robinhood MCP `place_equity_order` schema (observed Dec 17, 2026)
- Contradiction: the Dec 3 engineering blog describes trade approvals as a future feature, while the live MCP tools and Learn article show approvals already shipped — [engineering blog](https://robinhood.com/us/en/careers/blog/the-day-we-let-agents-trade/) vs. [Learn article](https://robinhood.com/us/en/learn/articles/getting-started-with-agentic-trading/)

**Customer agreement (Revised Dec 18, 2026 version posted on CDN; text extracted from PDF)**
- §29.1: Robinhood may provide an API/MCP "API Package" to third parties; "You may not use the API Package or develop Licensee Products without Robinhood's express written consent" — [Robinhood Customer Agreement](https://cdn.robinhood.com/assets/robinhood/legal/Robinhood%20Customer%20Agreement.pdf)
- §29: "External AI agents can place real trades and access your portfolio. If you are provided an API key(s), you should treat your API key(s) as sensitive credentials." Robinhood may revoke any API licensee's authorization "at any time, for any reason ... without prior notice"; API/MCP orders "may be rejected or cancelled" and "may be treated differently for purposes of order handling and routing, which may result in adverse execution quality and/or speed"; Robinhood may "terminate your account or disable your API/MCP connectivity for any reason, including ... excessive market data usage"; connectivity "is not guaranteed" — same source
- AI agent section: you are solely responsible for orders; "your AI agent may override your ability to review any actions proposed by your AI agent to the extent that you prompt or instruct your AI agent to do so"; revoking access does not cancel/unwind already-received instructions; agents "may misinterpret your prompts, generate erroneous, fabricated, or unintended outputs"; any instruction from an authenticated agent session "shall be final and binding upon you"; in a margin agentic account, agent orders can create margin debits and liquidation rights apply; you are responsible for ensuring agent activity does not amount to manipulation (spoofing, layering, wash trading, marking the close) "regardless of whether such conduct was intended by you"; account stays self-directed (Robinhood exercises no discretion) — same source
- §13: Robinhood may "at any time, at its sole discretion and without prior notice" restrict platform access, restrict deposits/withdrawals/trading, or terminate the account, including on "reasonable suspicion of ... inappropriate activity" — same source
- Robinhood "does not control, supervise, monitor, recommend, or audit" these AI agents; agentic trading "may involve the loss of your entire investment" — [Agentic trading landing](https://robinhood.com/us/en/agentic-trading) / [Agentic Trading overview](https://robinhood.com/us/en/support/articles/agentic-trading-overview/)

**Robinhood Crypto Trading API**
- Launched May 30, 2024 for US Robinhood Crypto customers; docs at docs.robinhood.com/crypto/trading/ — [Robinhood newsroom](https://robinhood.com/us/en/newsroom/robinhood-crypto-trading-api/); [Support: Crypto Trading API](https://robinhood.com/us/en/support/articles/crypto-api)
- Keys created in web crypto account settings with selectable permissions; v2 endpoint has fee tiers and counts toward 30-day volume, v1 does not — [Support: Crypto Trading API](https://robinhood.com/us/en/support/articles/crypto-api)
- Auth via x-api-key / x-signature / x-timestamp headers (Ed25519 key pair) — [apis.io mirror of OpenAPI spec](https://apis.io/apis/robinhood/robinhood-orders-api/) (third-party mirror)

### Inferences
- For "no human in the loop" on Robinhood, the sanctioned path is: open an MCP/agentic account, fund only what you're willing to risk, connect an agent via the Trading MCP, and turn approvals off in the app. Funding and margin/options-level changes remain human-only, which is a natural blast-radius cap.
- Robinhood offers no general-purpose equities/options REST API with API keys for retail scripts; equities/options automation is via the MCP (OAuth to an agent client). A plain Python script without an LLM would have to act as an MCP client (Robinhood lists "any localhost platform" as supported) — this needs verification.
- Unofficial libraries (robin_stocks and similar) log in with your password against private endpoints. The agreement does not name them, but §29.1 (no use of the API package without consent) plus §13 discretionary restriction make account-restriction risk real; with an official MCP path available, there is no good reason to use them.
- The agreement makes every agent-session instruction binding — any prompt-injected or hallucinated order is the customer's loss.

### Gaps
- Exact list of "certain trades" that still require approval when approvals are off was not found.
- No authoritative per-day/position limits set by Robinhood for agentic accounts were found (only "limits" you set for in-app Robinhood Agents, unspecified).
- Did not find any public Robinhood statement specifically about robin_stocks or documented account closures for unofficial API use; no reliable source found.
- Official crypto API rate limits not verified (third-party wrapper claims 100 req/min, 300 burst).

## Alternatives built for automation (Alpaca, IBKR, Tradier, Schwab, Hyperliquid) and paper trading

### Takeaway
Alpaca is the simplest purpose-built option (free paper trading using the same API as live, $0 commissions on stocks/ETFs/options, crypto via the same API). Interactive Brokers has the broadest order types/assets but needs a persistent gateway process. Schwab's Trader API works for your own account only. Tradier is options-focused with a sandbox. Hyperliquid is effectively off-limits to US persons under its terms.

### Cited Findings
- Alpaca: paper trading is "free and available to all Alpaca users"; paper-only account needs only an email; real-time simulation using free real-time data; live accounts for individuals and businesses; fractional shares for 2,000+ stocks (market orders only); crypto tradable 7 days a week via API — [Alpaca Trading API docs](https://docs.alpaca.markets/us/docs/trading-api)
- Alpaca markets itself as "Built for traders who code, automate, and deploy agents"; $0 commissions on retail stock/ETF/equity option trades, with reserved right to charge fees if order flow is deemed non-retail; multi-leg options supported — [Alpaca Trading API page](https://alpaca.markets/trading-api)
- Alpaca Elite: $30,000 minimum net deposit tier — [Alpaca Elite](https://alpaca.markets/elite)
- Alpaca crypto is not FDIC/SIPC protected; Alpaca Crypto LLC is a FinCEN-registered MSB — [Alpaca Trading API page](https://alpaca.markets/trading-api)
- Alpaca's paper environment uses the same API shape, so moving paper to live needs minimal code changes; IBKR requires a persistent IB Gateway/TWS process; Tradier described as options-first — [DEV Community comparison](https://dev.to/pickuma/brokerage-apis-for-algorithmic-trading-alpaca-interactive-brokers-and-tradier-compared-11bi) (secondary)
- IBKR offers TWS API and a free Client Portal Web API (REST + WebSocket) — [IBKR Trading API Solutions](https://investors.interactivebrokers.com/en/trading/api-solutions.php)
- Schwab Trader API for individual developers is limited to the developer's own Schwab account; cited limit 10 requests/second — [itechguides comparison](https://www.itechguides.com/compare/interactive-brokers-client-portal-api-vs-charles-schwab-trader-api/) (secondary)
- Tradier pricing page lists per-contract index option fees (e.g., XSP $0.04/contract) and a $0.02/contract ORF — [Tradier pricing](https://tradier.com/individuals/pricing); third parties describe commission-free pricing plus API and a simulated (sandbox) environment — [BrokerChooser review](https://brokerchooser.com/broker-reviews/tradier-review), [apispine](https://apispine.com/tradier) (secondary)
- Hyperliquid terms treat US residents/citizens as "Restricted Persons"; interface geofenced — [Datawallet](https://www.datawallet.com/crypto/is-hyperliquid-available-in-the-usa) (secondary). Hyperliquid API "agent wallets" can place/cancel orders but cannot withdraw; approved via `approveAgent`; API keys deactivate after 180 days — [Chainstack docs](https://docs.chainstack.com/reference/hyperliquid-exchange-approve-agent), [Privy docs](https://docs.privy.io/recipes/hyperliquid/agents-and-subaccounts)

### Inferences
- For building and testing a signal-following system, Alpaca's free paper account is the lowest-friction sandbox; Robinhood has no paper-trading mode for agents (none found), so a test on Robinhood means real money.
- Hyperliquid's agent-wallet model (trade but not withdraw) is a good least-privilege design, but US-person restrictions make it unsuitable for a US retail user.

### Gaps
- Alpaca retail crypto fee schedule, options availability in paper accounts, and whether Alpaca has an official MCP server were not confirmed.
- Current Schwab Trader API pricing/approval process and IBKR fee details not verified from primary docs.
- Tradier API plan pricing not confirmed from official source.

## Pattern day trader rules, settlement, and other US regulatory constraints

### Takeaway
The $25,000 pattern-day-trader minimum is gone: FINRA's new intraday margin standard took effect June 4, 2026 (firms may phase in until Oct 20, 2027). Cash accounts still face T+1 settlement and Reg T good-faith/free-riding rules, which a high-frequency signal follower can easily trip.

### Cited Findings
- FINRA Rule 4210 amendments replace day-trading margin requirements with intraday margin standards, removing the PDT designation and $25,000 minimum; effective June 4, 2026; phase-in allowed until October 20, 2027; margin accounts must hold equity to cover intraday margin deficits — [FINRA Regulatory Notice 26-10](https://www.finra.org/rules-guidance/notices/26-10)
- SEC approved the change around April 14, 2026 — [Bloomberg](https://www.bloomberg.com/news/articles/2026-04-14/sec-approves-plan-removing-day-trading-limit-for-small-investors); Schwab stopped counting day trades from June 8 — [Schwab](https://www.schwab.com/learn/story/sec-approves-scrapping-25000-day-trader-minimum); E*TRADE lists new minimum as the standard $2,000 margin minimum — [E*TRADE](https://us.etrade.com/knowledge/library/margin/pattern-day-trading-rule-change)
- US equities settle T+1 — [SEC/Investor.gov T+1 bulletin](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/new-t1-settlement-cycle-what-investors-need-know-investor-bulletin)
- Cash accounts may trade only with settled funds under Reg T; freeriding requires a 90-day freeze — [SEC: Trading in Cash Accounts](https://www.sec.gov/investor/alerts/cashaccounts.pdf); good-faith violation = buying with unsettled proceeds then selling before settlement — [J.P. Morgan/Chase](https://www.chase.com/personal/investments/learning-and-insights/article/how-to-avoid-cash-trading-violations); penalties vary by broker — [Ally](https://ally.com/invest/disclosures/unsettled-proceeds-sales)
- Robinhood agreement: user is responsible for agent activity not constituting spoofing, layering, wash trading, marking the close, etc., and for any employer pre-clearance rules if the user is a FINRA-associated person — [Robinhood Customer Agreement](https://cdn.robinhood.com/assets/robinhood/legal/Robinhood%20Customer%20Agreement.pdf)

### Inferences
- Copying many tracked accounts can produce rapid round-trips; in a cash account this risks good-faith violations; in a margin agentic account, agent orders can create margin debt and liquidations.
- Each broker's implementation date for the PDT removal may differ; check Robinhood specifically.

### Gaps
- Robinhood's specific implementation date of the intraday margin standard was not confirmed.
- Wash-sale tax implications of frequent automated trading were not researched.

## Risk controls best practice and documented risks of LLM agents placing real-money trades

### Takeaway
Prompt-level safeguards are considered inadequate; documented crypto-agent losses and academic work show prompt and memory injection can trigger unauthorized transactions. Ingesting untrusted text (e.g., Telegram messages) and giving the same agent order authority is the core danger. Hard, code-level limits outside the LLM (dedicated small account, max order size, max daily loss, symbol allowlist, kill switch, idempotency) are the recommended pattern.

### Cited Findings
- ElizaOS research: prompt injection can trigger unauthorized crypto transfers; "memory injection" is even more effective; prompt-based safeguards are "fundamentally inadequate" — [arXiv 2503.16248, "AI Agents in Cryptoland"](https://arxiv.org/html/2503.16248v1)
- TradeTrap (simulated): prompt injection dropped an adaptive LLM trading agent's return from 7.81% to 0.89% — [arXiv 2512.02261](https://arxiv.org/pdf/2512.02261)
- Reported incidents (secondary, unverified): ~$250k loss by the "Lobstar Wilde" agent (Feb 2026) from soft policy + wrong-magnitude execution; ~$175k Grok/Bankrbot "confused deputy" incident (May 2026); AIXBT (Mar 2025) dashboard takeover — [DEV Community write-up](https://dev.to/ppcvote/six-crypto-ai-agent-heists-what-static-prompt-analysis-catches-what-it-doesnt-45fg)
- SlowMist warned traders to limit permissions granted to AI agents; least-privilege recommended — [MEXC News](https://www.mexc.com/news/956874) (secondary)
- Robinhood's own controls: idempotency keys against duplicate orders, per-tool rate limits to throttle loops, kill switches, separate order path; it explicitly did not rely on prompt engineering for safety — [Robinhood engineering blog](https://robinhood.com/us/en/careers/blog/the-day-we-let-agents-trade/)
- Robinhood: agents "can make errors, misread instructions, or act on outdated information"; strategies "may move quickly and may be hard to monitor or stop in real time" — [Agentic Trading overview](https://robinhood.com/us/en/support/articles/agentic-trading-overview/)
- Robinhood MCP tool guidance: never substitute a default quantity; use `ref_id` for idempotent retries; prefer marketable limit over plain market for price protection — Robinhood MCP `place_equity_order` schema (observed Dec 17, 2026)

### Inferences
- Recommended architecture: (1) a reader component that parses Telegram/stupidmoney data into structured signals with no trading tools; (2) a deterministic, non-LLM rules engine enforcing position caps, per-order notional cap, max daily loss, max orders/day, symbol allowlist, no margin/options unless intended; (3) a narrow executor with only order tools on a small dedicated account. This separates untrusted text from order authority.
- Start in Alpaca paper (or Robinhood with approvals ON) and only switch approvals off after a track record.
- Keep the agentic account as cash (not margin) to cap losses at deposited funds.

### Gaps
- Found no primary-source (regulator or broker) documented incident of an LLM agent placing erroneous real-money equity trades at a US broker; incident evidence is crypto-centric and mostly secondary.
- No FINRA/SEC retail-specific guidance on AI agent trading found in this pass; SEC Market Access Rule 15c3-5 style pre-trade controls are a broker-side analogue but were not researched.
