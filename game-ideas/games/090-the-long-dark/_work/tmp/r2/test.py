# test.py KIND "codes" "regex" [width]  -> reviews of that kind that match and have none of the codes
import json,re,sys
K,codes,rx=sys.argv[1:4]; W=int(sys.argv[4]) if len(sys.argv)>4 else 60
R=json.load(open('tmp/r2/all.json')); C={}
for f in('neg','pos'):
    for l in open(f'tmp/r2/codes-{f}.tsv'):
        n,c=l.rstrip('\n').split('\t'); C[n]=set(c.split())
s=set(codes.split()); X=re.compile(rx,re.I); hit=k=0
for r in R:
    n=r['n']
    if n[0] not in K: continue
    m=list(X.finditer(r['text']))
    if not m: continue
    if C[n]&s: hit+=1; continue
    k+=1; print(n,' // '.join(re.sub(r'\s+',' ',r['text'][max(0,a.start()-W):a.end()+W]) for a in m[:2]))
print('with code',hit,'without',k)
