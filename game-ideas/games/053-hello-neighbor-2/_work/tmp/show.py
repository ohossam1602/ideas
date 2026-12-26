import json,io,sys,re
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
want=sys.argv[1].split(",")
lim=int(sys.argv[2])
R={}
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); R[r["n"]]=r
for n in want:
    r=R.get(n)
    if not r: print(n,"MISSING"); continue
    t=r["text"].replace("\n"," ")
    print(f'{n} [{r["language"]} {r["date"]} {r["hours_then"]}h helpful {r["helpful"]}{" refunded" if r.get("refunded") else ""}] {t[:lim]}')
