# word-list test: test.py N|P "codes" "regex" [width] -> snippets from reviews WITHOUT any of the codes (read them, then mend by hand)
import json,re,sys
g,codes,rx=sys.argv[1:4]; w=int(sys.argv[4]) if len(sys.argv)>4 else 45
R={r['n']:r for r in json.load(open('all.json'))}; C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(f):
        n,c=l.rstrip('\n').split('\t'); C[n]=set(c.split())
s=set(codes.split()); k=0; tot=0
for n in C:
    if n[0]!=g: continue
    t=re.sub(r'\s+',' ',R[n]['text']); ms=list(re.finditer(rx,t,re.I))
    if not ms: continue
    tot+=1
    if C[n]&s: continue
    k+=1; print(n,'['+' '.join(sorted(C[n]))+']',' || '.join(t[max(0,m.start()-w):m.end()+w] for m in ms[:2]))
print('hits',tot,'without code',k)
