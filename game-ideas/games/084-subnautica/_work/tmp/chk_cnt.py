import json,re,sys
T={}
import collections
def load(f):
    t=collections.defaultdict(set)
    for l in open('/home/user/gmwork/games/084-subnautica/_work/tmp/'+f):
        if l.startswith('#') or not l.strip(): continue
        p=l.split(); t[p[0]]|=set(p[1:])
    return t
kind,theme,rx=sys.argv[1:4]
t=load('themes.txt' if kind=='N' else 'themes-pos.txt')[theme]
R=[json.loads(l) for l in open('/home/user/gmwork/games/084-subnautica/_work/reviews/raw.jsonl',encoding='utf8')]
c=re.compile(rx,re.I)
h={d['n'] for d in R if (d.get('n') or '').startswith(kind) and c.search(d['text'])}
print(theme,'tally',len(t),'regex',len(h),'both',len(t&h),'only tally',sorted(t-h,key=lambda x:int(x[1:])),'\nonly regex',sorted(h-t,key=lambda x:int(x[1:])))
