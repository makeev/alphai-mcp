# AlphAI MCP server

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![ChatGPT plugin](https://img.shields.io/badge/ChatGPT-Plugin%20directory-10a37f)](https://chatgpt.com/plugins/plugin_asdk_app_6ac9df3f46e88191914f16c4af63ce64)
[![Official MCP Registry](https://img.shields.io/badge/MCP%20Registry-io.github.makeev%2Falphai--mcp-blue)](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.makeev%2Falphai-mcp/versions/latest)
[![mcp.so](https://img.shields.io/badge/mcp.so-Listed-1c1c1c)](https://mcp.so/servers/alphai-mcp)
[![Glama](https://glama.ai/mcp/connectors/io.github.makeev/alphai-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.makeev/alphai-mcp)
[![Mentioned in Awesome MCP Servers](https://awesome.re/mentioned-badge.svg)](https://github.com/punkpeye/awesome-mcp-servers)

[AlphAI](https://alphai.io) gives your agent scored stock news and SEC filings over the
Model Context Protocol (MCP). Compare a company's earnings with prior
guidance or find insiders buying shares. Each news result links to its source.

**Hosted endpoint** `https://mcp.alphai.io/mcp` · [Connect](#connect) · [Run a client](examples/README.md) · [22 tools](#tools-22)

![Claude Code shows three AlphAI stories. The first has a relevance score of 8/10, 40 sources and positive sentiment for PANW.](assets/trending.png)

<details>
<summary>See sample JSON response (alphai_trending)</summary>

Claude Code called `alphai_trending(limit=3, detail="full")` on December 26, 2026.
The image shows the formatted transcript. Here are selected fields from
`structuredContent.result[0]`. [Open the full response](examples/sample_trending_response.json)
for all three articles, including the reasoning behind each sentiment label.

```json
{
  "uid": "10a3540fee801baf",
  "story_id": "7b33113960551e60",
  "sources_count": 40,
  "relevance_score": 8,
  "category": "mergers_acquisitions",
  "tickers": [
    "PANW"
  ],
  "analysis": {
    "ticker_analysis": [
      {
        "ticker": "PANW",
        "sentiment": "positive"
      }
    ]
  },
  "time_published": "2026-12-26T04:47:00+00:00",
  "created_at": "2026-12-26T05:51:21.791363+00:00"
}
```

`uid` identifies this article. Other coverage of the same event shares its `story_id`.
`sources_count` counts distinct outlets, while `sources` lists up to ten domains.
`time_published` comes from the publisher and
`created_at` records when AlphAI received the article.

</details>

## Connect

Use `https://mcp.alphai.io/mcp` over **Streamable HTTP**. Pick one setup per client.

[Installation guide for agents](llms-install.md) · [Client examples](examples/README.md)

### OAuth 2.1 for apps and IDEs

Sign in to AlphAI in your browser and approve access. You don't need an API key.

| Client | How to connect |
| --- | --- |
| ChatGPT | [Install AlphAI](https://chatgpt.com/plugins/plugin_asdk_app_6ac9df3f46e88191914f16c4af63ce64) from the plugin directory. Select `@AlphAI` in a new chat. |
| Claude Desktop or claude.ai | In Connectors, add a custom web connector named AlphAI and paste the server URL. |
| Claude Code | `claude mcp add --transport http alphai https://mcp.alphai.io/mcp` then open `/mcp` to sign in. |
| Codex CLI | `codex mcp add alphai --url https://mcp.alphai.io/mcp`. Run `codex mcp login alphai` if the browser doesn't open. |
| Gemini CLI | `gemini mcp add --transport http alphai https://mcp.alphai.io/mcp` with Code Assist Standard or Enterprise. |
| Gemini | On the web, add a custom app in Connected Apps if available. In Gemini Enterprise, choose **Data store → Custom MCP server**. |
| Grok | Open [Connectors](https://grok.com/connectors), choose **New Connector → Custom** and paste the URL. |

<details>
<summary>Cursor, VS Code, Windsurf and local stdio clients</summary>

Merge the AlphAI entry into your existing config, then connect in your editor.

**Cursor** (`~/.cursor/mcp.json` or `.cursor/mcp.json`)

```json
{ "mcpServers": { "alphai": { "url": "https://mcp.alphai.io/mcp" } } }
```

**VS Code** (`.vscode/mcp.json`)

```json
{ "servers": { "alphai": { "type": "http", "url": "https://mcp.alphai.io/mcp" } } }
```

**Windsurf** (Cascade, `~/.codeium/windsurf/mcp_config.json`)

```json
{ "mcpServers": { "alphai": { "serverUrl": "https://mcp.alphai.io/mcp" } } }
```

**Local stdio clients** can launch the bridge with `npx -y mcp-remote https://mcp.alphai.io/mcp`.
The bridge opens your browser on first use.

</details>

### Bearer API key for scripts and bots

[Create a free API key](https://alphai.io/account/api-keys). Set `ALPHAI_API_KEY` in
your environment and send `Authorization: Bearer $ALPHAI_API_KEY` on each request.
Keep the key out of URLs, chat and version control.

In **n8n**, choose **MCP Client Tool → HTTP Streamable** and save the key
as a Bearer credential for the server URL above.

<details>
<summary>Claude Code with a key, Codex CLI and Antigravity</summary>

In a Bash or Zsh terminal, run the command for your client. Keep the single quotes
so Claude Code saves the variable reference and reads the key when it starts.

```bash
claude mcp add --transport http alphai https://mcp.alphai.io/mcp --header 'Authorization: Bearer ${ALPHAI_API_KEY}'
```

```bash
codex mcp add alphai --url https://mcp.alphai.io/mcp --bearer-token-env-var ALPHAI_API_KEY
```

In **Antigravity**, include the Bearer header to avoid a `401` during `initialize`.
Merge this entry into `~/.gemini/config/mcp_config.json`. Replace the placeholder privately
and reload the IDE or restart the CLI.

```json
{
  "mcpServers": {
    "alphai": {
      "serverUrl": "https://mcp.alphai.io/mcp",
      "headers": { "Authorization": "Bearer ak_live_YOUR_KEY" }
    }
  }
}
```

</details>

## Try these prompts

- Use AlphAI to show the three latest NVDA stories. Group repeat coverage and link to a source for each story.
- Find news on NVDA, AMD, TSM and AVGO from the past 24 hours with relevance 7 or higher. Use `collapse_stories=true` and cite each source.
- Find open-market insider buying clusters over the last 30 days. Count independent buyers only. Link to their Form 4 filings and separate purchase dates from filing dates.
- Compare the latest NVDA results with management's prior guidance for the same quarter. Check revenue and EPS in `vs_prior_guidance`. Cite the filing and flag any missing comparison.
- List this week's US economic releases. Separate upcoming releases from those whose scheduled time has passed. Link to coverage and flag cancellations or delays.

## What does MCP add to web search?

- **Group coverage by story.** By December 16, 2026, 64 outlets had published 167 articles about [Broadcom's earnings](https://alphai.io/stories/1f064cb2726f12f8). With `collapse_stories=true`, a news search returns one result for that story.
- **Read fewer bytes.** In an October 2026 sample of 20 articles, `detail="compact"` cut the JSON from 56 KB to 12 KB. You still get scores and source links.
- **Follow SEC filings.** From November 30 to December 7, 2026, the median time from EDGAR acceptance to an analyzed item was 3.5 minutes for 8-K and 6-K reports and 4.8 minutes for Form 4. [See the measurements](https://alphai.io/quality).

## Tools (22)

MCP Server URL: https://mcp.alphai.io/mcp

- `alphai_news_search` - Search by topic or ticker and filter by date, category, relevance or SEC filing item.
- `alphai_ticker_news` - Get the latest news for one ticker, including insider filings.
- `alphai_trending` - Rank the past 48 hours of news by relevance and freshness, grouping repeat coverage by default.
- `alphai_stories` - Browse events covered by at least two publishers, ranked by importance or ordered by the latest article.
- `alphai_story` - Open a story by `story_id` for its source articles and, when ready, a summary with cited facts.
- `alphai_actionable_now` - Find recent news above your actionability and novelty thresholds.
- `alphai_insider_news` - Find SEC Form 4 trades and filter sales by `decision` (discretionary, plan_like or unknown).
- `alphai_insider_clusters` - Find companies where several insiders bought shares on the open market.
- `alphai_pair_analysis` - Compare news for two tickers and see which articles mention both.
- `alphai_article` - Get the summary and analysis for one article by `uid`, including available SEC details.
- `alphai_earnings` - Read results and management guidance from SEC 8-K and 6-K filings and compare them with prior guidance.
- `alphai_earnings_calendar` - Look up confirmed reporting dates up to 45 days ahead and see who reported in the past seven days.
- `alphai_calendar` - See the US economic release schedule and links to coverage.
- `alphai_macro` - Read macro news alongside recent and upcoming economic releases.
- `alphai_tickers` - Look up supported tickers and confirmed earnings dates.
- `alphai_watchlist_brief` - Get grouped news, SEC filings and earnings dates for your saved watchlist.
- `alphai_radar` - Find tickers with unusual news activity across the market or on your watchlist.
- `search` - Find articles by company or topic for ChatGPT deep research.
- `fetch` - Retrieve a digest and source links by the ID returned by `search`.
- `alphai_alerts_list` - List your active ticker alerts and filters.
- `alphai_alerts_subscribe` - Create a ticker alert or change its filters.
- `alphai_alerts_unsubscribe` - Remove a ticker alert from your account.

Only the last two tools can change your alerts. Ask for approval before using them.
The [tool reference](https://alphai.io/mcp) covers arguments and defaults. ChatGPT's plugin may lag the hosted server during review.

## Scan headlines and follow new arrivals

Start with `detail="compact"` on news search, ticker news, trending, insider news,
actionable news, macro news or pair analysis. The default is `"full"` on these seven tools.
Use `alphai_article(uid)` for the summary and analysis of a result you want to explore.
Each lookup counts as another tool call.

- **Group a feed.** Set `collapse_stories=true` on `alphai_news_search` or `alphai_ticker_news`. Both default to individual articles. Trending uses `dedupe=true` by default.
- **Poll new arrivals.** Start a search with `{"tickers":["MSFT"],"sort":"ingested","detail":"compact"}`. The first page is a sample. Save `next_cursor`, pass it as `cursor` with the same filters and sort, and keep paging until a successful empty response. Use publication order for history. Ingested mode excludes backfills and later edits.
- **Keep every match.** Leave collapsing off when polling and group by `story_id` locally. Collapsing can hide later articles about the same event. Omit text queries and `event_type` in ingested mode. [Response formats and cursor handling](https://alphai.io/mcp#news-detail)

## Company filings and tickers

Use `alphai_news_search` with one `item` code to select 8-K filings. For example,
`{"tickers":["MSFT"],"item":"5.02"}` finds officer or director changes. Other examples
include bankruptcy (`1.03`), cybersecurity incidents (`1.05`), acquisitions or dispositions
(`2.01`), results (`2.02`), listing notices (`3.01`) and non-reliance on prior
financial statements (`4.02`). The filter implies `source_type=["sec_form8k"]`.

For earnings, `vs_prior_guidance` compares results with management's previous outlook
when available. Check `numbers_verified_from_document`. It can be false when a figure
couldn't be matched. Verify figures against the linked filing.

`BRK.B` resolves to `BRK-B`. A ticker feed or a search by `tickers` without `query`
or `q` can include US coverage tagged `SAP` for `SAP.DE` and `ASML` for `ASML.AS`.
This works in one direction. Check `ticker_note` and `listing_matches` before applying
a figure to a particular listing. The original ticker tags stay intact.

### Corporate events

In full results, look for `event` on 8-K filings, 6-K earnings releases and PR Newswire
releases. Filter by `event_type` on `alphai_news_search` or `alphai_ticker_news`.

<details>
<summary>All 17 event types, facts and filters</summary>

The possible values of `event.type` are `earnings`, `earnings_date`, `exec_change`,
`m_and_a`, `offering`, `debt_financing`, `dividend`, `buyback`, `contract_award`,
`guidance_update`, `stock_split`, `listing_notice`, `shareholder_vote`, `bankruptcy`,
`restructuring`, `clinical_regulatory`, `other`. The block also gives the company's
`role` (`seller` when it sells a business, assets or a stake it owns), the `stage` of a
deal or an offering, the `counterparty` (the buyer when the company sells), and `facts`
quoted from the document. A fact has the fields `{name, value, number, number_high, unit, scale}`.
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

</details>

### Insider sale label

Use `decision="discretionary"` on `alphai_insider_news` to find sales an insider
appears to have chosen. A sale outside a 10b5-1 plan can still cover taxes on vesting.

<details>
<summary>How AlphAI classifies sales and what the 12 decision reasons mean</summary>

Full Form 4 results in `alphai_insider_news` and `alphai_article` carry the label
in `insider.decision`. Only sales (transaction code `S`) receive a label.
Purchases, dispositions to the issuer (`D`) and other codes carry `null`.

| Decision | Interpretation | Possible `decision_reason` values |
| --- | --- | --- |
| `discretionary` | No plan or paperwork explains the sale. | `open_market`, `exercise_and_sell`, `sold_all_vested` |
| `plan_like` | A plan, tax obligation or similar requirement explains the sale. | `plan_10b5_1`, `tax_withholding`, `exercise_cover`, `stated_non_discretionary` |
| `unknown` | The filing leaves the reason unclear. | `partial_vest_sale`, `cover_ambiguous`, `mixed_acquisitions`, `price_disputed`, `no_lines` |

For several sales in one event, any discretionary sale takes precedence, followed
by unknown, then plan-like. The largest sale that sets the label supplies the reason,
which can also be `null`.

AlphAI reads the whole filing. A footnote can name a plan even when
`is_10b5_1=false`. The `decision` filter works with `ticker`, `is_10b5_1`,
date ranges and `sort="ingested"`. If AlphAI revises a label later, polling
by ingestion time won't deliver the same event again.

</details>

## Tiers

| | Free | Basic | Pro |
|---|---|---|---|
| Monthly price | $0 (no card) | $2.99 | $9.99 |
| Tool calls per minute | 20 | 60 | 150 |
| Tool calls per day | 100 | 10,000 | 100,000 |
| Alert tools | No | Yes | Yes |
| News items per page | Up to 20 | Up to 20 | Up to 50 |
| News archive | 30 days | 90 days | 180 days |
| Saved watchlist | 10 companies | Unlimited | Unlimited |
| Radar delay | 60 min | 15 min | None |

The Free plan covers personal, non-commercial use.

Radar refreshes each minute and returns up to 100 rows per call on every plan.
Delays apply to the entire snapshot, including headlines. Collection and processing take
additional time. [Compare plans](https://alphai.io/pricing)

## Authentication and discovery

Before signing in, read the [MCP Server Card](https://mcp.alphai.io/mcp/server-card),
[AI Catalog](https://alphai.io/.well-known/ai-catalog.json) or [Markdown reference](https://alphai.io/mcp.md).
The transport itself requires authentication, including for `tools/list`.

OAuth 2.1 supports dynamic client registration and PKCE. The scopes are `tools.read`,
`tools.bulk` and `alerts.write`. If an older connection lacks `alerts.write`, disconnect
and reconnect to authorize changes to your alerts. API keys carry all scopes.
Both methods share your account's MCP quota.

## Agent skills

- [Research workflows](https://github.com/makeev/alphai-holiday-skills) include a portfolio check-up and a guidance scorecard. Install with `npx skills add makeev/alphai-holiday-skills --skill '*'`.
- [Claude Code skills](https://github.com/makeev/alphai-claude-skills) cover stock briefs, market news, insider activity, peer comparisons and alerts.

## Links

- [Playground and MCP docs](https://alphai.io/mcp) · [REST API and SDKs](https://alphai.io/developers) · [Changelog](https://alphai.io/changelog)
- [ChatGPT plugin](https://chatgpt.com/plugins/plugin_asdk_app_6ac9df3f46e88191914f16c4af63ce64) · [Glama](https://glama.ai/mcp/connectors/io.github.makeev/alphai-mcp) · [mcp.so](https://mcp.so/servers/alphai-mcp)
- [Official MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.makeev%2Falphai-mcp/versions/latest) · [Raycast Store](https://www.raycast.com/raycast/model-context-protocol-registry) · [Grok Build Directory](https://grok-build.directory/plugins/alphai)

This repository contains the [registry manifest](server.json) and [MIT-licensed](LICENSE)
client examples for the hosted server. News data is subject to [AlphAI's terms](https://alphai.io/terms)
and publisher rights. AlphAI provides summaries and analysis for research. Full article
bodies and investment advice are outside the service.
