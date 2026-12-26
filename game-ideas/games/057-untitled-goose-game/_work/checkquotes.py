import sys,json,re,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rev={}
for line in open(sys.argv[1],encoding='utf-8'):
    d=json.loads(line); rev[d['n']]=d['text']
def norm(s):
    s=s.lower()
    s=re.sub(r"[\u2018\u2019\u201c\u201d'\"`]","",s)
    s=re.sub(r"[^a-z0-9]+"," ",s)
    return s.strip()
for f in sys.argv[2:]:
    t=open(f,encoding='utf-8').read()
    n=bad=0
    for m in re.finditer(r'"([^"\n]{6,300})"\s*\(((?:[NP]\d+)[^)]*)\)',t):
        q=m.group(1); ids=re.findall(r'[NP]\d+',m.group(2))
        n+=1
        parts=[norm(x) for x in q.split('...')]
        ok=any(i in rev and all(p in norm(rev[i]) for p in parts if p) for i in ids)
        if not ok:
            bad+=1; print(f.split('/')[-1],'NOT FOUND',ids,'|',q)
    print(f.split('/')[-1],'quotes',n,'bad',bad)
