import sys, json
sys.stdout.reconfigure(encoding="utf-8")
p = sys.argv[1]; lim = int(sys.argv[2]); want = sys.argv[3:]
d = {}
for line in open(p, encoding='utf-8'):
    r = json.loads(line); d[r['n']] = r
for n in want:
    r = d.get(n)
    if not r: print(n, 'none'); continue
    print(f"[{n} | {r['date'][:7]} | {r['hours_then']} h | {r['language']} | helpful {r['helpful']}] {r['text'][:lim]}")
    print()
