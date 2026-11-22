# Lansary Company Intelligence — Agent Demo

Source-cited industrial company intelligence for autonomous agents and AI assistants.

## What this is

Minimal examples of connecting to Lansary's MCP server and REST API. Free discovery and company search. Paid full intelligence via x402 ($0.01 USDC per operation on Base).

Estate: ~330k company syntheses, millions of claims and evidence links. Specialised in industrial verticals (defence, aerospace, nuclear, rail, energy, manufacturing, etc.).

## Quick start — MCP

Add to Claude Desktop / Cursor / any MCP client:

```json
{
  "mcpServers": {
    "lansary": {
      "url": "https://mcp.lansary.com"
    }
  }
}
```

Tools include company search (free) and synthesis / claims / evidence / relationships (paid).

## REST API (no account)

```bash
# Free search
curl "https://mcp.lansary.com/agent/v1/search?q=BAE%20Systems"

# Coverage
curl "https://mcp.lansary.com/agent/v1/coverage"
```

Paid endpoints return HTTP 402; pay with USDC on Base via x402 (facilitated by Coinbase CDP). Recipient: `0xf9c94a4e979E6E2644BDfB10c2B1A74709B0c684`.

## Python x402 example

See `lansary_x402_client.py` in this repo.

## Upsell

Paid API responses can be followed by fixed-price human-reviewed reports (Company DD from £2,500, Supplier DD, Mandates from £30k/90 days).

## Independence

Lansary holds no position in covered organisations. Every finding is source-cited, dated and bounded. See [The Lansary Standard](https://lansary.com/standard/).

## License

MIT for demo code. Intelligence remains Lansary's.
