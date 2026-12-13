# Lansary in Google Sheets (60 seconds)

1. Get a key: https://lansary.com/agents/ (or `curl -X POST https://mcp.lansary.com/agent/v1/keys -H 'Content-Type: application/json' -d '{"email":"you@company.com"}'`). 15 free credits a month.
2. In your sheet: **Extensions → Apps Script**, paste [`Lansary.gs`](Lansary.gs), save.
3. **Project Settings → Script properties → Add**: `LANSARY_API_KEY` = your key.
4. In any cell:

| Formula | What you get | Cost |
|---|---|---|
| `=LANSARY_SEARCH("Babcock")` | candidates with entity_ref and company number | free |
| `=LANSARY_STATUS(A2)` | UK filing position, sanctions/debarment match, conduct flags, recent awards | 1 credit |
| `=LANSARY_SCREEN(A2)` | compliance and conduct screen | 2 credits |
| `=LANSARY_EVENTS("01003142,04402220")` | new company events | 2 credits, free when nothing is new |
| `=LANSARY_DOSSIER("co:01003142")` | full company dossier summary | 10 credits |
| `=LANSARY_SECTORS()` | open tenders and award winners for 29 verticals | free |
| `=LANSARY_BALANCE()` | credits left and your top-up link | free |

Results are cached for 6 hours, so recalculating a sheet does not spend credits twice. Not found means not charged. When credits run out the cell shows your top-up link: US$1 buys 500 credits by card, with optional automatic top-up.

Start with [`../data/sample-industrial-verticals.csv`](../data/sample-industrial-verticals.csv): 30 aerospace, defence, nuclear, rail, space and construction companies with company numbers ready for `=LANSARY_STATUS()`.
