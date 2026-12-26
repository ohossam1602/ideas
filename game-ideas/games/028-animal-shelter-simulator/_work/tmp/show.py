import sys, json
sys.stdout.reconfigure(encoding="utf-8")
want = set(sys.argv[2:])
for line in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(line)
    if r.get("n") in want:
        print(f"[{r['n']} | {r.get('date')} | {r.get('hours_then')} h | {r.get('language')} | helpful {r.get('helpful')}] {r.get('text')}")
        if r.get("dev_response"): print("   DEV:", r.get("dev_response"))
