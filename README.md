# Lansary Company Intelligence — agent examples

Source-cited company intelligence for agents and applications. Free company search and estate coverage; paid records settle per call in USDC on Base with x402, or with workspace credits.

- Website and docs: https://lansary.com/agents/
- MCP server (Streamable HTTP, no sign-in): `https://mcp.lansary.com/mcp`
- REST API: `https://mcp.lansary.com/agent/v1` (OpenAPI: `/agent/v1/openapi.json`)
- x402 discovery: https://mcp.lansary.com/.well-known/x402 (the live 402 challenge is authoritative)
- llms.txt: https://lansary.com/llms.txt

## Quick start: MCP

```json
{
  "mcpServers": {
    "lansary": { "url": "https://mcp.lansary.com/mcp" }
  }
}
```

29 tools: free search, graph search, coverage and briefs; paid company records, depth sections, market intelligence and supplier assurance.

## Quick start: REST

```bash
# Free search, then use the reference_token from a result
curl "https://mcp.lansary.com/agent/v1/search?q=BAE%20Systems&limit=3"
curl "https://mcp.lansary.com/agent/v1/coverage"

# Paid route: without payment you get HTTP 402 and a PAYMENT-REQUIRED header
curl -i "https://mcp.lansary.com/agent/v1/company/ref/{reference_token}/snapshot"
```

Each client IP gets 3 free dossier or specialist calls per UTC day. After that, paid routes return an x402 v2 challenge: exact scheme, USDC on Base mainnet (`eip155:8453`), facilitated by Coinbase CDP, paid to `0xf9c94a4e979E6E2644BDfB10c2B1A74709B0c684`. Unknown companies are never charged.

## x402 prices (USD, per call)

| Route (under `/agent/v1/company/ref/{reference_token}/`) | Price |
|---|---|
| `snapshot` | $0.20 |
| `synthesis`, `claims`, `raw-evidence`, `relationships` | $0.50 |
| `contracts`, `supply-chain`, `officers`, `filing-status` | $0.75 |
| `depth`, `section-market`, `section-regulation` | $1.00 |
| `section-capabilities` | $1.25 |
| `section-connections` | $1.50 |
| `section-contracts`, `section-customers`, `section-suppliers` | $2.00 |
| `section-financials` | $2.50 |
| `dossier` | $6.00 |
| `unlock` (30-day entity entitlement) | $8.00 |
| `dossier-plus` (dossier plus every released depth section) | $10.00 |

Market intelligence (`/agent/v1/market/...`): company-exposure $0.50, sector-exposure $0.75, rns-events $0.50, tender-award-feed $0.50, award-winners $2.00. Supplier assurance (`/agent/v1/assurance/...`): check $2.00, lite $0.75, compliance-screen $0.50.

## Python example

See `lansary_x402_client.py`. It shows the free calls and how the 402 challenge arrives; use an x402 client library to sign and pay.

## Independence

Lansary holds no position in covered organisations. Every finding is source-cited and dated. See [The Lansary Standard](https://lansary.com/standard/).

## License

MIT for the demo code. The data remains Lansary's.
