# Lansary on Apify: run company intelligence from Clay, n8n, Make or Zapier

Pay per result through your own Apify account, with **$0 charged when nothing matches**. Every Actor below is live in the Apify Store.

| Actor | What it returns | Price |
|---|---|---|
| [Global Company Intelligence Dossier](https://apify.com/lansary/company-intelligence-dossier) | Source-cited dossier per company across the 20 dimensions (ownership, financials, customers, suppliers, hiring, capabilities, regulation and more) | $0.02 per company |
| [Global Company Change Feed](https://apify.com/lansary/uk-contract-winners-company-events) | New UK, EU and US company events: contract awards, subcontracts, tenders | $0.002 per event |
| [Company Contracts, Buyers & Supply-Chain Record](https://apify.com/lansary/company-contracts-buyers-filing) | Contracts won, buyers, supply chain and filing position per company | $0.002 per company |
| [Public Contract Award Winners](https://apify.com/lansary/public-contract-award-winners-leads) | Active companies per sector, with award volumes and top buyers | $0.002 per company |
| [Listed Company Public Contract Exposure](https://apify.com/lansary/listed-company-public-contract-exposure) | Listed parents ranked by public-contract exposure in 29 sectors | $0.002 per listed parent |

## Call any Actor in one HTTP request

```bash
curl -X POST "https://api.apify.com/v2/acts/lansary~company-intelligence-dossier/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" -d '{"companies":["Rolls-Royce Holdings","Balfour Beatty"]}'
```

- **Clay:** add an HTTP API column with the request above, map `companies` to your company-name column.
- **n8n / Make / Zapier:** use the Apify app or an HTTP node with the same URL.

Want the raw API instead? One key, 15 free credits a month, then $1 for 500 credits: see the [main README](../README.md).
