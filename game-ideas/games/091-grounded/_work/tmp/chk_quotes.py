import json,re,glob
base='/home/user/gmwork/games/091-grounded/'
D={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); D[d['n']]=re.sub(r'\s+',' ',d.get('text') or d.get('review') or '')
def norm(s): return re.sub(r'[^a-z0-9]+','',s.lower().replace('’',"'"))
ND={k:norm(v) for k,v in D.items()}
for f in sorted(glob.glob(base+'[01][0-9]-*.md')):
    for i,l in enumerate(open(f,encoding='utf8'),1):
        for m in re.finditer(r'"([^"]{6,})"',l):
            q=norm(m.group(1))
            if len(q)<10: continue
            after=l[m.end():m.end()+60]
            c=re.search(r'\(([^)]*?[NP]\d+[^)]*)\)',after)
            if not c: continue
            nums=re.findall(r'[NP]\d+',c.group(1))
            ok=any(q in ND.get(n,'') for n in nums)
            if not ok:
                where=[k for k,v in ND.items() if q in v][:5]
                print(f[-32:],i,'|',m.group(1)[:90],'| cited',nums,'| found in',where)
