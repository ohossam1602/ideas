import json, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
rows = {r["n"]: r for r in map(json.loads, open("_work/reviews/raw.jsonl", encoding="utf-8"))}
args = sys.argv[1:]
width = int(args[1]); skip = set(args[2].split(",")) if len(args) > 2 else set()
lines = open(args[0], encoding="utf-8").read().split("\n")
for no, line in enumerate(lines, 1):
    ids = [i for i in re.findall(r"\b[NP]\d{1,4}\b", line) if i not in skip and i in rows]
    if not ids: continue
    print(f"== L{no}: {line.strip()[:260]}")
    for i in dict.fromkeys(ids):
        t = rows[i]["text"].replace("\n", " ")
        print(f"   {i} ({len(t)}): {t[:width]}")
