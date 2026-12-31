import json,sys,re
R={}
for l in open("/home/claude/gmwork/games/069-gang-beasts/_work/reviews/raw.jsonl"):
    r=json.loads(l)
    if r.get("n"):R[r["n"]]=r
mx=int(sys.argv[1]); h=sys.argv[2]
for c in sys.argv[3:]:
    r=R[h+c]; t=re.sub(r'\s+',' ',r['text']); print(f"{h}{c} {r['date'][:7]} {t[:mx]}{' …['+str(len(t))+']' if len(t)>mx else ''}\n")
