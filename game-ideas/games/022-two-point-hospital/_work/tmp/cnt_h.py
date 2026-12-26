import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
src=open('tmp/count.py',encoding='utf-8').read()
themes=eval('{'+src.split('themes={',1)[1].split('\n}',1)[0]+'}')
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
pos=[r for r in rows if r['kind']=='positive' and r['n']]
neg=[r for r in rows if r['kind']=='negative' and r['n']]
h=re.compile(themes['humour'],re.I); v=re.compile(themes['radio/voice'],re.I); m=re.compile(themes['music'],re.I)
for name,rs in (('pos',pos),('neg',neg)):
    a=sum(1 for r in rs if h.search(r['text'])); b=sum(1 for r in rs if h.search(r['text']) or v.search(r['text'])); c=sum(1 for r in rs if v.search(r['text']) or m.search(r['text']))
    print(name,len(rs),'humour',a,'humour|voice',b,'voice|music',c)
allr=[r for r in rows]
for k in('positive','negative'):
    rs=[r for r in allr if r['kind']==k]
    print(k,len(rs),'voice|music',sum(1 for r in rs if v.search(r['text']) or m.search(r['text'])))
