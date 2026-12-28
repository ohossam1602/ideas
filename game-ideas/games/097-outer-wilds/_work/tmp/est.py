import json,re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf8')]
def est(t):
    c=0
    for ch in t:
        o=ord(ch)
        c+= 1.1 if o>0x2e80 else (0.45 if o>0x370 else 0.25)
    return c
import collections
d=collections.Counter()
for r in rows:
    t=re.sub(r'\s+',' ',r['text'])
    k=r['n'][0]; cjk=r['language'] in('schinese','tchinese','japanese','koreana')
    for cap in (800,1500,2500,99999):
        c=cap//2 if cjk else cap
        d[k,cap]+=est(t[:c])
    d[k,'lang',r['language']]+=est(t)
for k in d: print(k,int(d[k]))
