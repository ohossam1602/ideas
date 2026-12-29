import json,re,sys
B='/home/claude/run/game-ideas/games/090-the-long-dark/_work/tmp/r2/'
R={r['n']:r for r in json.load(open(B+'all.json'))};C={}
for f in('neg','pos'):
    for l in open(B+f'codes-{f}.tsv'):
        a,b=l.rstrip('\n').split('\t');C[a]=set(b.split())
def ws(name,kind,codes,rx,w=70,show=True,mx=3):
    s=set(codes.split());h=[]
    tot=0;co=0
    for n in R:
        if n[0]!=kind: continue
        m=list(re.finditer(rx,R[n]['text'],re.I))
        if C[n]&s: co+=1; tot+=bool(m); continue
        if m: h.append((n,m))
    print(f'##### {name} {kind}: coded {co}, of them hit by words {tot}; uncoded hits {len(h)}')
    if show:
        for n,m in h:
            t=R[n]['text'];out=[];last=-999
            for x in m:
                if x.start()-last<w: continue
                out.append(re.sub(r'\s+',' ',t[max(0,x.start()-w):x.end()+w]));last=x.end()
                if len(out)>=mx: break
            print(n,'['+' '.join(sorted(C[n]))+']',' … '.join(out))
