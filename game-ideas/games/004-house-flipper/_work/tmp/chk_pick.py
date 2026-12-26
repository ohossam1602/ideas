import re,random,sys,json
sys.stdout.reconfigure(encoding="utf-8")
cited={}
for f in ('08-what-players-liked.md','09-what-players-disliked.md'):
    for i,line in enumerate(open('D:/Omar Games/games/004-house-flipper/'+f,encoding='utf-8'),1):
        for m in re.finditer(r'\b([NP]\d{1,4})\b',line):
            cited.setdefault(m.group(1),(f[:2],i,line.strip()))
keys=sorted(cited)
random.seed()
pick=random.sample(keys,5)
rows={}
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
print(len(keys),'cited; picked',pick)
for n in pick:
    f,i,line=cited[n]
    print(f'== {n} {f}:{i} :: {line[:400]}')
    r=rows.get(n)
    print('   REVIEW',r['date'],r['hours_total'],'helpful',r['helpful'],'::',' '.join(r['text'].split())[:900] if r else 'NOT FOUND')
