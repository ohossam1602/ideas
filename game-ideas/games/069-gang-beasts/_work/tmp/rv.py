import json,sys,re
R={}
for l in open("/home/claude/gmwork/games/069-gang-beasts/_work/reviews/raw.jsonl"):
    r=json.loads(l)
    if r.get("n"):R[r["n"]]=r
for c in sys.argv[1:]:
    r=R[c]; print(f"### {c} {r['date'][:10]} [{r.get('language','')}] {re.sub(r'\s+',' ',r['text'])}\n")
