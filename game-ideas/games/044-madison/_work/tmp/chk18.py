import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
x=re.compile(r'do not listen|natalie|hitzel|tape.{0,80}(sing|song|eli\b|elizabeth)|(eli|elizabeth).{0,80}(sing|song|tape)',re.I)
for r in rows:
    t=r.get('text','').replace('\n',' / ')
    m=x.search(t)
    if m: print(r.get('n'),r['date'],'|',t[max(0,m.start()-120):m.end()+160])
