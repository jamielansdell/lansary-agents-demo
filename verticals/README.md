# Vertical quickstarts: 7 Lansary sites, one API

Every Lansary site runs on the same company intelligence estate: **328,000+ companies**, 6.5 million cited claims and 6.8 million evidence links, synthesised across **20 dimensions**: ownership, financials, assets, liabilities, capabilities, certifications, employees, hiring, business won, growth objectives, partners, customers, suppliers, shipping routes, pain points, commercial opportunities, market context, regulatory context, trade context and relationships. The specialist sites add sector depth on top.

One key works everywhere: **15 free credits every month, then US$1 for 500 credits by card**. Lookup $0.002 · section $0.002 · enrichment by domain $0.005 · verification $0.01 · snapshot or dossier $0.025. Search is free.

```bash
curl -X POST https://mcp.lansary.com/agent/v1/keys -H "Content-Type: application/json" -d '{"email":"you@company.com"}'
export LANSARY_API_KEY=lsk_live_...
```

| Site | Focus | Company directory | Find companies (free) | Active companies in the sector |
|---|---|---|---|---|
| [lansary.com](https://lansary.com/) | All 29 verticals | [lansary.com/companies/](https://lansary.com/companies/) | `curl "https://mcp.lansary.com/agent/v1/search?q=Rolls-Royce%20Holdings&limit=5"` | any of the 28 sector codes |
| [lansarydefence.com](https://lansarydefence.com/) | Defence | [lansarydefence.com/companies/](https://lansarydefence.com/companies/) | `curl "https://mcp.lansary.com/agent/v1/search?q=Babcock%20International&limit=5"` | `curl -H "Authorization: Bearer $LANSARY_API_KEY" "https://mcp.lansary.com/agent/v1/market/award-winners?sector=defence&limit=25"` |
| [lansaryaerospace.com](https://lansaryaerospace.com/) | Aerospace | [lansaryaerospace.com/companies/](https://lansaryaerospace.com/companies/) | `curl "https://mcp.lansary.com/agent/v1/search?q=Rolls-Royce%20Holdings&limit=5"` | `curl -H "Authorization: Bearer $LANSARY_API_KEY" "https://mcp.lansary.com/agent/v1/market/award-winners?sector=aerospace&limit=25"` |
| [lansarynuclear.com](https://lansarynuclear.com/) | Nuclear | [lansarynuclear.com/companies/](https://lansarynuclear.com/companies/) | `curl "https://mcp.lansary.com/agent/v1/search?q=Cavendish%20Nuclear&limit=5"` | `curl -H "Authorization: Bearer $LANSARY_API_KEY" "https://mcp.lansary.com/agent/v1/market/award-winners?sector=nuclear&limit=25"` |
| [lansaryrail.com](https://lansaryrail.com/) | Rail | [lansaryrail.com/companies/](https://lansaryrail.com/companies/) | `curl "https://mcp.lansary.com/agent/v1/search?q=Network%20Rail&limit=5"` | `curl -H "Authorization: Bearer $LANSARY_API_KEY" "https://mcp.lansary.com/agent/v1/market/award-winners?sector=rail&limit=25"` |
| [lansaryspace.com](https://lansaryspace.com/) | Space | [lansaryspace.com/companies/](https://lansaryspace.com/companies/) | `curl "https://mcp.lansary.com/agent/v1/search?q=Surrey%20Satellite%20Technology&limit=5"` | `curl -H "Authorization: Bearer $LANSARY_API_KEY" "https://mcp.lansary.com/agent/v1/market/award-winners?sector=space&limit=25"` |
| [lansaryconstruction.com](https://lansaryconstruction.com/) | Construction & infrastructure | [lansaryconstruction.com/companies/](https://lansaryconstruction.com/companies/) | `curl "https://mcp.lansary.com/agent/v1/search?q=Balfour%20Beatty&limit=5"` | `curl -H "Authorization: Bearer $LANSARY_API_KEY" "https://mcp.lansary.com/agent/v1/market/award-winners?sector=construction&limit=25"` |

## Then profile any company

```bash
REF=$(curl -s "https://mcp.lansary.com/agent/v1/search?q=Balfour%20Beatty&limit=1" | python3 -c "import sys,json;print(json.load(sys.stdin)['results'][0]['reference_token'])")
curl -H "Authorization: Bearer $LANSARY_API_KEY" "https://mcp.lansary.com/agent/v1/company/ref/$REF/snapshot"                       # 10 credits / $0.025
curl -H "Authorization: Bearer $LANSARY_API_KEY" "https://mcp.lansary.com/agent/v1/company/ref/$REF/section-financials"             # 1 credit / $0.002
curl -H "Authorization: Bearer $LANSARY_API_KEY" "https://mcp.lansary.com/agent/v1/company/ref/$REF/dossier"                        # 10 credits / $0.025
```

Sections: financials, contracts, customers, suppliers, connections, capabilities, market, regulation. Sector codes: aerospace, defence, nuclear, rail, space, construction, energy, environment-water, maritime, telecoms, digital-technology, healthcare and 16 more (see `/agent/v1/market/sectors`).

No code? Use the [Apify Actors](../apify/), the [n8n workflows](../n8n/) or [Google Sheets functions](../sheets/).
