# -*- coding: utf-8 -*-
# refs2.py files... : for each review code in these files print the sentence of the manual and the review (cut)
import re, json, sys, io, os
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
root='D:/Omar Games/games/001-supermarket-simulator/'
revs={}
for l in open(root+'_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); revs[r['n']]=r
cut=int(sys.argv[1]); files=sys.argv[2].split(','); skip=set()
if len(sys.argv)>3 and sys.argv[3]!='-':
    for f in sys.argv[3].split(','):
        t=open(root+f,encoding='utf-8').read(); skip|=set(re.findall(r'\b([NP]\d{1,4})\b',t))
lo=int(sys.argv[4]) if len(sys.argv)>4 else 0; hi=int(sys.argv[5]) if len(sys.argv)>5 else 9999
claims={}
order=[]
for f in files:
    for i,line in enumerate(open(root+f,encoding='utf-8').read().split('\n'),1):
        for m in re.finditer(r'\b([NP]\d{1,4})\b',line):
            c=m.group(1)
            a=max(0,m.start()-170); b=min(len(line),m.end()+25)
            if c in skip: continue
            if c not in claims: claims[c]=[]; order.append(c)
            claims[c].append(f"[{f[:2]}:{i}] …{line[a:b]}")
print(len(order),'reviews')
for c in order[lo:hi]:
    r=revs[c]
    print(f"\n### {c} {r['date']} {r['hours_total']}h {r['language']} helpful {r['helpful']}")
    for s in claims[c]: print('  CLAIM',s)
    t=re.sub(r'\s+',' ',r['text'])
    print('  TEXT',t[:cut]+(' [+%d]'%(len(t)-cut) if len(t)>cut else ''))
