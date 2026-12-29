# ws.py G "codes" "regex" [width] [max]: word list over the reviews of group G without the codes; first year.month, lang
import json,re,sys
H='/home/claude/run/game-ideas/games/089-green-hell/_work/tmp/r2/'
g,codes,rx=sys.argv[1:4]; w=int(sys.argv[4]) if len(sys.argv)>4 else 60; mx=int(sys.argv[5]) if len(sys.argv)>5 else 3
R={r['n']:r for r in json.load(open(H+'all.json'))}; C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(H+f):
        n,c=l.rstrip('\n').split('\t'); C[n]=set(c.split())
s=set(codes.split()); k=tot=0
for n in C:
    if n[0]!=g: continue
    t=re.sub(r'\s+',' ',R[n]['text']); ms=list(re.finditer(rx,t,re.I))
    if not ms: continue
    tot+=1
    if C[n]&s: continue
    k+=1; out=[]; end=-1
    ww=w if ord(max(t[:200] or 'a'))<0x3000 else w//2
    for m in ms:
        if m.start()<end: continue
        a,b=max(0,m.start()-ww),m.end()+ww; end=b; out.append(t[a:b])
        if len(out)>=mx: break
    print(f"{n} {R[n]['date'][2:7]}: "+' || '.join(out))
print('hits',tot,'without',k)
