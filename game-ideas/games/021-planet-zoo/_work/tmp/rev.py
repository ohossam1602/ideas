import json,sys
sys.stdout.reconfigure(encoding="utf-8")
want=set(sys.argv[2:]); mx=int(sys.argv[1])
for line in open("reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(line)
    if str(r.get("n")) in want:
        print("=====",r["n"],r["kind"],r["date"],"h",r.get("hours_then"),"/",r.get("hours_total"),r["language"],"helpful",r["helpful"])
        print(r["text"][:mx]); print()
