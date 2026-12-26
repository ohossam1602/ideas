import json,sys
sys.stdout.reconfigure(encoding="utf-8")
lim=int(sys.argv[1]); want=sys.argv[2:]
R={}
for l in open("D:/Omar Games/games/017-hotel-renovator/_work/reviews/raw.jsonl",encoding="utf-8"):
    d=json.loads(l); R[d["n"]]=d
for n in want:
    d=R.get(n)
    if not d: print("?",n); continue
    t=d["text"].replace("\n"," / ")
    print(f'[{n} {d["date"][:7]} {d["hours_then"]}h {d["language"][:4]} hf{d["helpful"]}] {t[:lim]}')
