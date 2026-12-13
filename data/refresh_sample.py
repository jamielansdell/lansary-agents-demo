#!/usr/bin/env python3
"""Refresh the free sample in this folder from the live Lansary API (free calls only, no key needed).

  python3 refresh_sample.py            # rewrites sample-industrial-verticals.csv and sectors.csv
Then enrich it:  LANSARY_API_KEY=... python3 ../python/lansary_bulk_enrich.py sample-industrial-verticals.csv enriched.csv --call status
"""
import csv, json, os, urllib.parse, urllib.request

API = "https://mcp.lansary.com"
HERE = os.path.dirname(os.path.abspath(__file__))

def get(path):
    with urllib.request.urlopen(urllib.request.Request(API + path, headers={"Accept": "application/json", "User-Agent": "lansary-sample/1.0"}), timeout=60) as r:
        return json.loads(r.read())

def main():
    src = os.path.join(HERE, "sample-industrial-verticals.csv")
    rows = list(csv.DictReader(open(src, newline="", encoding="utf-8")))
    for row in rows:
        res = get("/agent/v1/search?" + urllib.parse.urlencode({"q": row["query"], "limit": 1})).get("results") or []
        if res:
            x = res[0]
            row.update(company_name=x.get("company_name") or "", entity_ref=x.get("entity_ref") or "", reference_token=x.get("reference_token") or "",
                       company_number=x.get("company_number") or "", countries="|".join(x.get("countries") or []), source_as_of=(x.get("source_as_of") or "")[:10])
    with open(src, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    sec = get("/agent/v1/market/sectors").get("sectors") or []
    with open(os.path.join(HERE, "sectors.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["sector", "open_tenders", "award_winners"]); [w.writerow([s["sector"], s["open_tenders"], s["award_winners"]]) for s in sec]
    print("Refreshed %d companies and %d verticals." % (len(rows), len(sec)))

if __name__ == "__main__":
    main()
