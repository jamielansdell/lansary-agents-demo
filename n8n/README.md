# n8n: daily supplier watch

Import [`lansary-supplier-watch.json`](lansary-supplier-watch.json) (Workflows → Import from file). Set an environment variable `LANSARY_API_KEY` (or replace the header with an n8n credential), and edit the `companies` list in the first node (comma-separated Companies House numbers). Optional filters: `region` (uk, eu, us), `sector` (any of the 29 verticals), `kinds`.

Each morning it asks for company events since the last run and passes each new event on (add Slack, email or a sheet after the last node). A poll that finds nothing new is free; otherwise 2 credits ($0.005) per poll.


## Company enrichment workflow

Import [`lansary-company-enrichment.json`](lansary-company-enrichment.json). It takes a comma-separated list of company names or numbers, finds each one with the free search, then pulls a company snapshot (10 credits with your key) carrying the company synthesis across 20 dimensions, the relationship graph and public-contract demand. Set `LANSARY_API_KEY` as an n8n environment variable (15 free credits every month, then $1 for 500 credits).
