import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n') and r.get('text')]
b=[(r['n']) for r in rows if re.search(r'bunker|бункер|地堡|掩体',r['text'],re.I)]
a=[(r['n']) for r in rows if re.search(r'amnesia|амнези|失忆症',r['text'],re.I)]
print('bunker',len(b),b); print('amnesia',len(a),a)
for n in ['P913','P19']: pass
for r in rows:
    if r['n'] in b:
        t=r['text'].replace('\n',' / '); m=re.search(r'bunker|бункер|地堡|掩体',t,re.I)
        print(r['n'],'|',t[max(0,m.start()-160):m.end()+100])
