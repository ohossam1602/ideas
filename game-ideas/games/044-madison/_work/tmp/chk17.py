import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
for n in ['N42','N208','N246','P32','P51','P68','P161','P234']:
    t=rows[n]['text'].replace('\n',' / ')
    m=re.search(r'\bdlc\b|maxwell',t,re.I)
    print(n,rows[n]['date'],'|',t[max(0,m.start()-200):m.end()+200])
