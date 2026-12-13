# Clay: Lansary HTTP enrichment blueprint

Bring your own Lansary key (free, 15 credits a month; US$1 = 500 credits by card). In Clay add an **HTTP API** enrichment column per recipe. Map JSON paths from one test row; then run the whole table.

Common headers for every column:

| Header | Value |
|---|---|
| `Authorization` | `Bearer {{your Lansary key}}` |
| `Accept` | `application/json` |
| `Idempotency-Key` | `{{Row ID}}-{{column name}}` (retries are not charged twice) |

## Waterfall

1. **Resolve** (free): `GET https://mcp.lansary.com/agent/v1/search?q={{Company Name}}&country={{Country ISO2}}&limit=1` → map `results[0].reference_token`, `results[0].entity_ref`, `results[0].company_number`. Works for UK, EU and US companies and listed groups.
2. **Supplier Status Check** (1 credit, UK): `GET https://mcp.lansary.com/agent/v1/assurance/status-check?reference_token={{reference_token}}` (or `company_number=`). Filing position, entity sanctions and debarment match (UK, OFAC SDN, EU, UN, World Bank), conduct flags, contract awards in the last 12 months.
3. **Compliance and conduct screen** (2 credits): `GET https://mcp.lansary.com/agent/v1/assurance/compliance-screen?reference_token={{reference_token}}`
4. **Company Snapshot** (10 credits, any country): `GET https://mcp.lansary.com/agent/v1/company/ref/{{reference_token}}/snapshot`
5. **Listed-market exposure** (2 credits): `GET https://mcp.lansary.com/agent/v1/market/company-exposure?reference_token={{reference_token}}`
6. **Full dossier** (10 credits, only for rows that pass your filter): `GET https://mcp.lansary.com/agent/v1/company/ref/{{reference_token}}/dossier`

Run step 6 conditionally (Clay "Only run if") to keep spend tiny: a 1,000-row table through steps 1–2 costs about $25.

## Daily watch

Add a scheduled column: `GET https://mcp.lansary.com/agent/v1/market/company-events?companies={{company_number}}&limit=25` (2 credits when something is new, free when nothing is). Clay's scheduled re-run turns the table into a supplier watch.

Errors: 404 = unknown company (not charged). 402 = out of credit; the body has `top_up_url`. 429 = back off and retry.
