# Free sample data

- [`sample-industrial-verticals.csv`](sample-industrial-verticals.csv): 30 companies across aerospace, defence, nuclear, rail, space and construction, resolved by the free search on 13 Dec 2026, with `entity_ref`, `reference_token` and Companies House numbers ready to call.
- [`sectors.csv`](sectors.csv): open tenders and award winners for the 29 verticals, from the free `/agent/v1/market/sectors` (award graph, award feed and RNS live to 11 Dec 2026).

Refresh both from the live API (free, no key): `python3 refresh_sample.py`

Enrich the sample (30 status checks = 30 credits = $0.06 after the 15 free monthly credits; US$1 buys 500):

```bash
export LANSARY_API_KEY=lsk_live_...
python3 ../python/lansary_bulk_enrich.py sample-industrial-verticals.csv enriched.csv --call status
```
