# usage: wt.py N|P "codes any" "regex" [width] : reviews that match the words but lack all codes
import json,sys,re,os
H=os.path.dirname(os.path.abspath(__file__))
R={r['n']:r for r in json.load(open(H+'/all.json'))}; C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(H+'/'+f):
        n,c=l.rstrip('\n').split('\t'); C[n]=set(c.split())
k,codes,rx=sys.argv[1:4]; w=int(sys.argv[4]) if len(sys.argv)>4 else 60
codes=set(codes.split()); X=re.compile(rx,re.I); hit=mis=0; both=0; tot=sum(1 for n in C if n[0]==k and C[n]&codes)
for n in sorted((n for n in R if n[0]==k and n[1].isdigit()),key=lambda n:int(n[1:])):
    t=re.sub(r'\s+',' ',R[n]['text']); ms=list(X.finditer(t))
    if not ms: continue
    hit+=1
    if C[n]&codes: both+=1; continue
    mis+=1; last=-1; s=[]
    for m in ms[:2]:
        if m.start()<last: continue
        s.append(t[max(0,m.start()-w):m.end()+w]); last=m.end()+w
    print(n,'|'.join(s))
print(f'== coded {tot}, words {hit}, both {both}, words without code {mis}')
