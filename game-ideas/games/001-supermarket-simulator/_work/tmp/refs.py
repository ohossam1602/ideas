# -*- coding: utf-8 -*-
import re, json, sys, io, os
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
root='D:/Omar Games/games/001-supermarket-simulator/'
revs={}
for l in open(root+'_work/reviews/raw.jsonl',encoding='utf-8'):
    try: r=json.loads(l)
    except Exception: continue
    revs[str(r.get('n'))]=r
mode=sys.argv[1]
if mode=='count':
    tot=set()
    for f in sorted(os.listdir(root)):
        if f.endswith('.md'):
            t=open(root+f,encoding='utf-8').read()
            c=re.findall(r'\b([NP]\d{1,4})\b',t)
            tot|=set(c)
            print(f,len(c),len(set(c)))
    print('all different',len(tot)); print(list(revs.keys())[:5], len(revs))
    ln=[len(revs[k]['text']) for k in tot if k in revs]
    print('chars of referenced reviews',sum(ln)); print('missing',[k for k in tot if k not in revs])
