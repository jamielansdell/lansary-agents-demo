#!/usr/bin/env python3
"""Bulk-enrich a CSV of companies with Lansary. Standard library only.

  export LANSARY_API_KEY=lsk_live_...      # free: https://lansary.com/agents/ (15 free credits a month)
  python3 lansary_bulk_enrich.py ../data/sample-industrial-verticals.csv out.csv --call status

Input columns used: company_number (UK), reference_token or entity_ref (any country), or company_name (resolved free via search).
--call status    Supplier Status Check, 1 credit ($0.002)   [needs a UK company number or reference]
--call screen    Compliance and conduct screen, 2 credits ($0.004)
--call snapshot  Company Snapshot, 10 credits ($0.02)
--call dossier   Full dossier, 10 credits ($0.02)
--dry-run        resolve and price the file without spending credits
Unknown companies return 404 and are not charged. On 402 the script stops and prints your top-up link (from US$1).
"""
import argparse, base64, csv, json, os, sys, time, urllib.error, urllib.parse, urllib.request

API = "https://mcp.lansary.com"
COST = {"status": 1, "screen": 2, "snapshot": 10, "dossier": 10}

def get(path, key=None):
    req = urllib.request.Request(API + path, headers={"Accept": "application/json", "User-Agent": "lansary-bulk-enrich/1.0"})
    if key:
        req.add_header("Authorization", "Bearer " + key)
        req.add_header("Idempotency-Key", "bulk-" + base64.urlsafe_b64encode(path.encode()).decode()[:60])
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.status, json.loads(r.read() or b"{}")
        except urllib.error.HTTPError as e:
            body = {}
            try: body = json.loads(e.read() or b"{}")
            except Exception: pass
            if e.code == 429 and attempt < 3:
                time.sleep(2 ** attempt * 2); continue
            return e.code, body
    return 429, {}

def token_for(row):
    if row.get("reference_token"): return row["reference_token"]
    if row.get("entity_ref"): return base64.urlsafe_b64encode(row["entity_ref"].encode()).decode().rstrip("=")
    if row.get("company_name"):
        s, j = get("/agent/v1/search?" + urllib.parse.urlencode({"q": row["company_name"], "limit": 1}))
        res = (j or {}).get("results") or []
        if res:
            row.setdefault("company_number", res[0].get("company_number") or "")
            return res[0].get("reference_token")
    return None

def path_for(call, row, token):
    num = (row.get("company_number") or "").strip()
    if call in ("status", "screen"):
        route = "/agent/v1/assurance/" + ("status-check" if call == "status" else "compliance-screen")
        return route + "?" + (urllib.parse.urlencode({"company_number": num}) if num else urllib.parse.urlencode({"reference_token": token}))
    return "/agent/v1/company/ref/%s/%s" % (token, call)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input"); ap.add_argument("output")
    ap.add_argument("--call", choices=COST, default="status")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    key = os.environ.get("LANSARY_API_KEY")
    if not key and not a.dry_run:
        sys.exit("Set LANSARY_API_KEY (free key: curl -X POST %s/agent/v1/keys -H 'Content-Type: application/json' -d '{\"email\":\"you@company.com\"}')" % API)
    rows = list(csv.DictReader(open(a.input, newline="", encoding="utf-8")))
    out, spent = [], 0
    for row in rows:
        token = token_for(row)
        if not token and not row.get("company_number"):
            row["lansary_result"] = "unresolved"; out.append(row); continue
        if a.dry_run:
            row["lansary_result"] = "would cost %d credit(s)" % COST[a.call]; out.append(row); continue
        code, j = get(path_for(a.call, row, token), key)
        if code == 402:
            print("Out of credits. Top up from US$1:", j.get("top_up_url") or j.get("buy_credits_url") or API + "/agent/v1/keys"); break
        if code == 404:
            row["lansary_result"] = "not found (not charged)"
        elif code == 200:
            spent += COST[a.call]
            j.pop("meta", None)
            row["lansary_result"] = json.dumps(j, ensure_ascii=False)[:30000]
        else:
            row["lansary_result"] = "error %s: %s" % (code, (j or {}).get("error", ""))
        out.append(row)
    fields = list(dict.fromkeys(k for r in out for k in r))
    with open(a.output, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(out)
    print("Wrote %d rows to %s; about %d credits ($%.3f)." % (len(out), a.output, spent, spent * 0.002))

if __name__ == "__main__":
    main()
