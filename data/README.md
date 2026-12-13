# Free sample data

- [`sample-industrial-verticals.csv`](sample-industrial-verticals.csv): 30 companies across aerospace, defence, nuclear, rail, space and construction, resolved by the free search on 13 Dec 2026, with `entity_ref`, `reference_token` and Companies House numbers ready to call.
- [`sectors.csv`](sectors.csv): open tenders and award winners for the 29 verticals, from the free `/agent/v1/market/sectors` (award graph to 6 Aug 2026, award feed and RNS to 11 Dec 2026).

Refresh both from the live API (free, no key): `python3 refresh_sample.py`

Enrich the sample (30 status checks = 30 credits = $0.75, inside the 100 free monthly credits):

```bash
export LANSARY_API_KEY=lsk_live_...
python3 ../python/lansary_bulk_enrich.py sample-industrial-verticals.csv enriched.csv --call status
```
