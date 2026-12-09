# AlphAI MCP server

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![ChatGPT plugin](https://img.shields.io/badge/ChatGPT-Plugin%20directory-10a37f)](https://chatgpt.com/plugins/plugin_asdk_app_6ac9df3f46e88191914f16c4af63ce64)
[![Official MCP Registry](https://img.shields.io/badge/MCP%20Registry-io.github.makeev%2Falphai--mcp-blue)](https://registry.modelcontextprotocol.io/v0/servers/io.github.makeev%2Falphai-mcp/versions/latest)
[![mcp.so](https://img.shields.io/badge/mcp.so-Listed-1c1c1c)](https://mcp.so/server/alphai-news/makeev)
[![Glama](https://glama.ai/mcp/connectors/io.github.makeev/alphai-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.makeev/alphai-mcp)
[![Mentioned in Awesome MCP Servers](https://awesome.re/mentioned-badge.svg)](https://github.com/punkpeye/awesome-mcp-servers)

**A [Model Context Protocol](https://modelcontextprotocol.io) (MCP) server for financial
news, stock market sentiment and SEC Form 4 insider trading data** — built for AI agents
and trading bots. Hosted at **`mcp.alphai.io`**, no install, OAuth (no API key to paste),
free tier 20 req/min and 100 req/day.

Every story is enriched with **per-ticker analysis**, a **category** (14 buckets), and a
**1–10 relevance score**, so an agent can filter to what actually matters before spending
a reasoning token.

> This repo is the public home + `server.json` manifest of the **hosted** AlphAI MCP
> server (the listing in the [ChatGPT plugin directory](https://chatgpt.com/plugins/plugin_asdk_app_6ac9df3f46e88191914f16c4af63ce64), on
> [Glama](https://glama.ai/mcp/connectors/io.github.makeev/alphai-mcp),
> [mcp.so](https://mcp.so/server/alphai-news/makeev), the
> [MCP Registry](https://registry.modelcontextprotocol.io) and
> [Awesome MCP Servers](https://github.com/punkpeye/awesome-mcp-servers)). The product is
> [AlphAI](https://alphai.io) — a financial-news platform built for AI agents. There is
> **nothing to self-host**: to use it, just connect to `https://mcp.alphai.io/mcp`.

## Connect

**ChatGPT:** install AlphAI from the [ChatGPT plugin directory](https://chatgpt.com/plugins/plugin_asdk_app_6ac9df3f46e88191914f16c4af63ce64).
Click **Install plugin**, then sign in to AlphAI and approve access.

The server speaks **Streamable HTTP** at `https://mcp.alphai.io/mcp`. Add it to any
OAuth-capable MCP client. Claude Code:

```bash
claude mcp add --transport http alphai https://mcp.alphai.io/mcp
```

Connecting opens a browser for **OAuth 2.1** (DCR + PKCE) — a login, no key to
copy-paste. ChatGPT, Claude Desktop / claude.ai, Cursor, VS Code, Windsurf and Gemini
connect the same way.

JSON config clients (Cline, Cursor and similar):

```json
{
  "mcpServers": {
    "alphai": {
      "type": "http",
      "url": "https://mcp.alphai.io/mcp"
    }
  }
}
```

### Other clients

| Client | Config |
|---|---|
| **ChatGPT** | [Plugin directory listing](https://chatgpt.com/plugins/plugin_asdk_app_6ac9df3f46e88191914f16c4af63ce64) → Install plugin |
| **Claude Desktop / claude.ai** | Settings → Connectors → Add custom connector → `https://mcp.alphai.io/mcp` |
| **Cursor** | `~/.cursor/mcp.json` → `{ "mcpServers": { "alphai": { "type": "http", "url": "https://mcp.alphai.io/mcp" } } }` |
| **VS Code Copilot** | `.vscode/mcp.json` → `{ "servers": { "alphai": { "type": "http", "url": "https://mcp.alphai.io/mcp" } } }` |
| **Generic** | Streamable HTTP, URL `https://mcp.alphai.io/mcp`, OAuth 2.1 |

## Tools (22)

MCP Server URL: https://mcp.alphai.io/mcp

- `alphai_news_search` - Full-text + filtered news search (query, tickers, category, dates, relevance, corporate `event_type`)
- `alphai_ticker_news` - Latest news for one ticker (optionally incl. insider; `event_type` keeps corporate events of the given types)
- `alphai_trending` - Top articles of the last 48h by relevance, reprints collapsed
- `alphai_stories` - Stories: events two or more publishers reported, summarised from their articles; `list=top` ranks the last 48h, `list=latest` pages newest-first
- `alphai_story` - One story by `story_id` (the key every news item carries): summary, key facts with sources, per-ticker read, open questions, plus the articles behind it
- `alphai_actionable_now` - Breaking, decision-grade news (actionability + novelty gate)
- `alphai_insider_news` - SEC Form 4 insider-trade news (each sale labelled `discretionary`, `plan_like` or `unknown`; `decision` filters by the label)
- `alphai_insider_clusters` - Issuers where several insiders bought on the open market in one run of purchases (Form 4, labeled per buyer)
- `alphai_pair_analysis` - Two-ticker read-across (news naming both companies)
- `alphai_article` - Fetch a single article by `uid` (adds a structured `earnings` read on SEC filings; an 8-K, a 6-K earnings release or a PR Newswire release also returns its `event` block)
- `alphai_earnings` - AlphAI's earnings reads per ticker from SEC 8-K and 6-K filings, every figure checked against the filing, guidance set against the previous outlook (`vs_prior_guidance`), plus the next report date
- `alphai_earnings_calendar` - Who reports when: confirmed report dates by day and session, up to 45 days ahead, and with `days_back` the companies that reported in the last 7 days
- `alphai_calendar` - Scheduled macro releases (CPI, FOMC, jobless claims) with times and the coverage that followed
- `alphai_macro` - Macro-economy feed (prints, central banks, rates, FX, commodities)
- `alphai_tickers` - Discover supported tickers (US stocks, ETFs, crypto & foreign listings, incl. each one's `next_report_date`)
- `alphai_watchlist_brief` - Recent news and filing events for your saved watchlist, on every plan
- `alphai_radar` - News activity and tone across the market or your saved watchlist, with linked evidence, 4h/24h windows and snapshot-pinned pagination
- `search` / `fetch` - Citation-ready article discovery and retrieval for compatible research clients
- `alphai_alerts_list` / `alphai_alerts_subscribe` / `alphai_alerts_unsubscribe` - Manage your own ticker alert subscriptions *(Basic/Pro; subscribe and unsubscribe need the `alerts.write` OAuth scope)*

All tools are **read-only** except the `alphai_alerts_*` writes, which only ever touch the
caller's own subscriptions. Full schemas, params and defaults are advertised by the server
(annotations included) and documented at [alphai.io/mcp](https://alphai.io/mcp). In the
ChatGPT plugin a new tool or argument appears after OpenAI reviews the update, so the
plugin can trail the server.

### Corporate events

News items that come from an SEC 8-K filing, a 6-K earnings release or a PR Newswire
release carry an `event` block in `alphai_news_search`, `alphai_ticker_news` and
`alphai_article`. Its `type` is one of 17: `earnings`, `earnings_date`, `exec_change`,
`m_and_a`, `offering`, `debt_financing`, `dividend`, `buyback`, `contract_award`,
`guidance_update`, `stock_split`, `listing_notice`, `shareholder_vote`, `bankruptcy`,
`restructuring`, `clinical_regulatory`, `other`. The block also gives the company's
`role` (`seller` when it sells a business, assets or a stake it owns), the `stage` of a
deal or an offering, the `counterparty` (the buyer when the company sells), and `facts`
quoted from the document. A fact is `{name, value, number, number_high, unit, scale}`:
`value` is the document's own wording (a normalized label for enumerated facts such as
`kind` or `frequency`), and the number, unit and scale are parsed from it. `also` lists
the other events of the same document with their own facts, such as a dividend or new
guidance inside an earnings release. A filing that reports several parts of one
`debt_financing`, `offering` or `exec_change` event (three tranches of notes, two
executives leaving) keeps the first part in `event` and lists the rest in `also` with
the same `type`. On `guidance_update`, the `direction` fact can be `narrow`: the company
calls the range narrowed, and the midpoint can still move, so compare `new_value` with
`prior_value`. `verified` is false when a quoted fact could not be found in the document
and was left out, or while the facts are still being read. The block usually appears
within minutes of the item and is `null` until then. Press coverage and Form 4 rows have
no event.

`event_type=["buyback", "dividend"]` on `alphai_news_search` and `alphai_ticker_news`
keeps items of those types (OR), including events listed in `event.also`. In
`alphai_news_search` it combines with tickers, category and dates, but not with `query`.
Neither tool takes it with `sort="ingested"`. To follow new events, poll
`alphai_news_search` in the default order with `from_date`. History depth follows the
plan's news archive.

### Insider sale label

Every Form 4 sale in the `insider` block of `alphai_insider_news`, and of `alphai_article`
on a Form 4 row, carries `decision` and `decision_reason`. `decision` is `discretionary`
when no plan or paperwork in the filing explains the sale: the insider chose to sell. It
is `plan_like` when the sale follows from a 10b5-1 plan or from paperwork, such as shares
sold to pay the tax on vesting or to cover an option exercise. It is `unknown` when the
filing does not say enough to tell. Only sales (`transaction_code` `S`) are labelled:
purchases, a sale to the issuer (`D`) and other codes carry `null`. An event with several
sales is `discretionary` if any of them is, else `unknown` if any of them is, else
`plan_like`. `decision_reason` names what decided the label, taken from the largest sale
that set it: `plan_10b5_1`, `tax_withholding`, `exercise_cover` or
`stated_non_discretionary` with `plan_like`; `open_market`, `exercise_and_sell` or
`sold_all_vested` with `discretionary`; `partial_vest_sale`, `cover_ambiguous`,
`mixed_acquisitions`, `price_disputed` or `no_lines` with `unknown`. The reason can be
`null` next to a label.

The label is read from the whole filing, not only from the 10b5-1 checkbox, so
`is_10b5_1=false` still includes tax sales, and `plan_10b5_1` can come with
`is_10b5_1: false` when a footnote names the plan. To keep only the sales an insider
chose to make, pass `decision="discretionary"` to `alphai_insider_news`. The three values
do not overlap: together with the events that hold no sale they add up to the unfiltered
feed. `decision` combines with `ticker`, `is_10b5_1`, the date range and
`sort="ingested"`. The label can be revised as the reading rules improve, and
`sort="ingested"` does not send a revised event again.

## Tiers

| | Free | Basic | Pro |
|---|---|---|---|
| Price | $0 (no card) | $2.99/mo | $9.99/mo |
| Rate limit — burst | 20 / min | 60 / min | 150 / min |
| Rate limit — daily | 100 / day | 10,000 / day | 100,000 / day |
| Alert tools | — | ✓ | ✓ |
| News page size | up to 20 | up to 20 | up to 50 (bulk) |
| News archive | 30 days | 90 days | 180 days |
| Radar market + saved watchlist | ✓ | ✓ | ✓ |
| Radar added delay | 60 min | 15 min | None |

Radar refreshes each minute. Delays apply to the complete snapshot, including
supporting headlines; collection and enrichment add processing time. Its
descriptive scores are not predictions or confirmed alerts. Radar accepts
up to 100 rows per call on every plan, with no separate ticker allowance; saved
watchlists retain their existing limits (Free 10 companies, paid unlimited).

## Authentication

**OAuth 2.1** with [Dynamic Client Registration (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
and [PKCE](https://datatracker.ietf.org/doc/html/rfc7636) per the
[MCP authorization spec](https://modelcontextprotocol.io/specification/authorization).
Compatible clients discover the OAuth metadata automatically — no manual API key setup.
Both tool discovery (`tools/list`) and calls require authentication. Headless
clients can use the same API key as the REST API in an `Authorization: Bearer
ak_live_…` header; never put a key in the URL. OAuth and API keys have tool parity.

OAuth scopes: `tools.read`, `tools.bulk` and `alerts.write`. `alphai_alerts_subscribe`
and `alphai_alerts_unsubscribe` answer `insufficient_scope` without `alerts.write`; a
connection approved before October 25, 2026 lacks it, so disconnect and reconnect once.
API keys carry every scope.

## Agent Skills

- **Research workflows for any agent:** **[makeev/alphai-holiday-skills](https://github.com/makeev/alphai-holiday-skills)**.
  Four skills that drive these tools: portfolio check-up, insider conviction, back from break and
  guidance scorecard. They install in Codex, Claude Code, Cursor, GitHub Copilot and Gemini CLI with
  `npx skills add makeev/alphai-holiday-skills --skill '*'`, and each workflow fits the Free plan.
- **Claude Code skills:** **[makeev/alphai-claude-skills](https://github.com/makeev/alphai-claude-skills)**.
  Stock brief, market pulse, insider radar, peer read-across and manage alerts.

## Links

- **Playground & docs** — https://alphai.io/mcp
- **REST API & SDKs** (Python + TypeScript) — https://alphai.io/developers
- **ChatGPT plugin** — https://chatgpt.com/plugins/plugin_asdk_app_6ac9df3f46e88191914f16c4af63ce64
- **Glama connector** — https://glama.ai/mcp/connectors/io.github.makeev/alphai-mcp
- **MCP Registry** — `io.github.makeev/alphai-mcp`
- **Changelog** — https://alphai.io/changelog

## Notes

- This is a **hosted** server — to *use* it, connect to `https://mcp.alphai.io/mcp`; there
  is nothing to self-host. This repo is the catalog home + `server.json` manifest.
- News, not advice. The tools summarize reporting; they don't give buy/sell calls.
- `raw_text` (full article bodies) is never served — copyright. Responses carry titles,
  AI summaries, per-ticker analysis, categories and relevance scores.

MIT licensed. Built by [AlphAI](https://alphai.io).
