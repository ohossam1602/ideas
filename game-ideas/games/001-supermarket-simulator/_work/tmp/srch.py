# -*- coding: utf-8 -*-
# srch.py "regex" [n] [width] : search all reviews
import re, json, sys, io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rx=re.compile(sys.argv[1],re.I|re.S); n=int(sys.argv[2]) if len(sys.argv)>2 else 12; w=int(sys.argv[3]) if len(sys.argv)>3 else 90
c=0
for l in open('D:/Omar Games/games/001-supermarket-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); t=re.sub(r'\s+',' ',r['text'])
    m=rx.search(t)
    if m:
        c+=1
        if c<=n: print(r['n'],r['language'],r['helpful'],':',t[max(0,m.start()-w):m.end()+w])
print('TOTAL',c)
