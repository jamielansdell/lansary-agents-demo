# Lansary Company Intelligence API: quickstarts for 29 verticals

[![jamielansdell/lansary-agents-demo MCP server](https://glama.ai/mcp/servers/jamielansdell/lansary-agents-demo/badges/score.svg)](https://glama.ai/mcp/servers/jamielansdell/lansary-agents-demo)

Company intelligence for spreadsheets, enrichment tools, scripts and agents: **328,000+ companies** across **29 sectors**, each synthesised across **20 dimensions** (ownership, financials, assets, liabilities, capabilities, certifications, employees, hiring, business won, growth objectives, partners, customers, suppliers, shipping routes, pain points, commercial opportunities, market context, regulatory context, trade context and relationships), backed by 6.5 million cited claims and 6.8 million evidence links. Free company search; company lookup ($0.002), enrichment by domain ($0.005), business verification and ownership chains ($0.01), financial health checks and dossiers ($0.025), bulk matching and company monitoring with webhooks, plus company events (UK/EU/US), sanctions and debarment screening, public contracts and listed-company exposure. One estate behind seven sites: lansary.com, lansarydefence.com, lansaryaerospace.com, lansarynuclear.com, lansaryrail.com, lansaryspace.com and lansaryconstruction.com.

**Get a key in one call. 15 free credits every month. US$1 buys 500 more by card.** Calls that find nothing are free.

```bash
curl -X POST https://mcp.lansary.com/agent/v1/keys \
  -H "Content-Type: application/json" -d '{"email":"you@company.com"}'
# -> {"api_key":"lsk_live_...", "balance_credits":15, "top_up":{"url":"...","from_usd":1}, ...}

curl "https://mcp.lansary.com/agent/v1/search?q=Rolls-Royce%20Holdings&limit=1"   # free: returns reference_token
curl -H "Authorization: Bearer $LANSARY_API_KEY" \
  "https://mcp.lansary.com/agent/v1/company/ref/<reference_token>/snapshot"       # 10 credits ($0.025 via x402), 20-dimension synthesis
```

Prefer a page? Get a key at [lansary.com/agents](https://lansary.com/agents/). Using Claude? [Add Lansary from the connector directory](https://claude.ai/directory/connectors/lansary).

## What's in this repo

| Folder | For | Time to first result |
|---|---|---|
| [`sheets/`](sheets/) | Google Sheets custom functions: `=LANSARY_STATUS()`, `=LANSARY_EVENTS()`, `=LANSARY_DOSSIER()`, `=LANSARY_SEARCH()` | 60 seconds |
| [`clay/`](clay/) | Clay HTTP API enrichment blueprint (status, screen, snapshot, events) | 5 minutes |
| [`n8n/`](n8n/) | n8n workflow: daily supplier watch over UK/EU/US company events | 5 minutes |
| [`n8n/`](n8n/) | n8n workflow: company enrichment, names in, 20-dimension profiles out | 5 minutes |
| [`apify/`](apify/) | Lansary Actors on Apify: call from Clay, n8n, Make or Zapier, pay per result | 2 minutes |
| [`verticals/`](verticals/) | Quickstarts for all 7 Lansary sites (defence, aerospace, nuclear, rail, space, construction and all sectors) | 60 seconds |
| [`python/`](python/) | Bulk CSV enricher (standard library only) | 2 minutes |
| [`data/`](data/) | Free sample: 30 aerospace, defence, nuclear, rail, space and construction companies with ready-to-call references, plus live counts for all 29 verticals | now |
| [`mcp/`](mcp/) | MCP client configs (Claude, Cursor, VS Code and others) | 30 seconds |

## Prices (with a key, or pay per call via x402)

Every API key gets **15 free credits a month**; then **US$1 buys 500 credits** ($0.002 a credit) by card, Apple Pay, Google Pay or Link, with optional automatic top-up. Agents without a card can pay per call in USDC on Base via x402, from **$0.002 to a $0.05 ceiling**.

| Call | Credits | x402 (USDC) |
|---|---|---|
| Company lookup by company number, LEI, ticker, ISIN, CIK or domain (`/agent/v1/lookup`) | 1 | $0.002 |
| Patents and IP, grants and subsidies, facilities, contracts, supply chain, officers, filing status, company sections | 1 | $0.002 |
| Supplier Status Check, new UK tenders since your last call | 1 | $0.002 |
| Bulk company matching (`POST /agent/v1/match/bulk`, up to 250 rows; unmatched rows free) | 1 per matched row | key only |
| Company enrichment by domain (`/agent/v1/enrich?domain=`, 50,775 live company domains) | 2 | $0.005 |
| Company events, compliance and conduct screen, claims, relationships, evidence, market and exposure feeds | 2 | $0.005 |
| Business verification (`/agent/v1/verify`), corporate ownership chain (`/agent/v1/ownership`) | 5 | $0.01 |
| Company monitoring with signed webhooks (`/agent/v1/monitors`) | 5 per company per 30 days | key only |
| Award-winner lead list, assurance check (lite) | 8 | $0.015 |
| Company Snapshot, dossier, Unlock, synthesis, depth, full assurance check, Financial Health Check (`/agent/v1/financials/health`) | 10 | $0.025 |
| Dossier Plus | 20 | $0.05 |

Search, coverage and sector counts are free. Unknown companies, invalid input and polls that find nothing new are never charged. Live lists: `GET https://mcp.lansary.com/agent/v1/keys`, `https://mcp.lansary.com/.well-known/x402` (41 paid routes) and the OpenAPI spec (68 paths, [3.1](https://mcp.lansary.com/agent/v1/openapi.json) and [3.0.3](https://mcp.lansary.com/agent/v1/openapi-3.0.json)). The MCP server exposes 54 tools.

## MCP

```json
{ "mcpServers": { "lansary": { "url": "https://mcp.lansary.com/mcp" } } }
```

Streamable HTTP, 54 tools. Free tools work with no sign-in. Paid tools accept a Lansary API key (`Authorization: Bearer <key>`, or `api_key` on the tool call) or a Lansary account through the standard MCP OAuth flow (`/.well-known/oauth-authorization-server`, dynamic client registration). The `lansary_get_api_key` tool issues a key inside the conversation.

## The 29 verticals

Aerospace · Agriculture & food · Automotive · Chemicals & materials · Construction · Consulting & professional services · Culture, media & sport · Defence · Digital technology · Education · Energy · Environment & water · Financial services · Government & public sector · Healthcare · Hospitality & facilities · Logistics · Manufacturing & industrials · Maritime · Mining & extractives · Mobility · Nuclear · Rail · Real estate · Retail & consumer · Space · Telecoms · Multi-sector · Other

Live open-tender and award-winner counts per vertical: `GET https://mcp.lansary.com/agent/v1/market/sectors` (free), snapshot in [`data/sectors.csv`](data/sectors.csv).

## Links

- API reference: https://mcp.lansary.com/agent/v1/docs (OpenAPI: `/agent/v1/openapi.json`)
- Website: https://lansary.com/agents/
- llms.txt: https://mcp.lansary.com/llms.txt
- The Lansary Standard: https://lansary.com/standard/

Lansary holds no position in covered organisations. Every finding is source-cited and dated.
