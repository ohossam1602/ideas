import sys, json, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
want = set(sys.argv[1:])
for line in open("reviews/raw.jsonl", encoding="utf-8"):
    try: r = json.loads(line)
    except Exception: continue
    if r.get("n") in want:
        print("=====", r["n"], r["date"], "hours", r.get("hours_then"), "lang", r.get("language"), "helpful", r.get("helpful"))
        print(r["text"][:4500])
