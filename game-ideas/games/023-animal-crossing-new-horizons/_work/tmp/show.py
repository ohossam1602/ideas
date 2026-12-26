import json,sys
sys.stdout.reconfigure(encoding="utf-8")
a=sys.argv[1]; lo=int(sys.argv[2]); hi=int(sys.argv[3])
for line in open(r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\reviews\raw.jsonl',encoding='utf-8'):
    r=json.loads(line)
    if r['n'][0]==a and lo<=int(r['n'][1:])<=hi:
        print(f"[{r['n']} {r['score']}/10 {r['date'][:7]} {r['what']}] {r['text']}")
