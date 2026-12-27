import re,json,sys,glob,os
base='/home/user/gmwork/games/098-superliminal/'
rv={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); rv[d.get('n')]=d
if len(sys.argv)<2:
    d=list(rv.values())[0]; print({k:(str(v)[:80]) for k,v in d.items()})
    c={}
    for f in sorted(glob.glob(base+'[01]*.md')):
        t=open(f,encoding='utf8').read()
        s=set(re.findall(r'\b[NP]\d{1,4}\b',t)); c[os.path.basename(f)[:2]]=len(s)
        for x in s: c.setdefault('all',set()).add(x)
    a=c.pop('all'); print(c,len(a)); print(sum(len(rv[x].get('text') or rv[x].get('t') or '') for x in a if x in rv), [x for x in a if x not in rv])
