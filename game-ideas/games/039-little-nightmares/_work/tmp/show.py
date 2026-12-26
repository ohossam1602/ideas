import json, sys
sys.stdout.reconfigure(encoding="utf-8")
path = sys.argv[1]
want = sys.argv[2:]
d = {}
for line in open(path, encoding="utf-8"):
    r = json.loads(line)
    d[r["n"]] = r
for n in want:
    r = d.get(n)
    if not r:
        print("??", n); continue
    print(f"[{n} | {r['date'][:7]} | {r['hours_then']} h | {r['language']} | helpful {r['helpful']}]")
    print(r["text"])
    print("-----")
