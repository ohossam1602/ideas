# usage: add.py neg|pos  (stdin: "12 a b c" per line) -> codes-*.tsv
import sys,os
H=os.path.dirname(os.path.abspath(__file__)); g=sys.argv[1]; L='N' if g=='neg' else 'P'; f=f'{H}/codes-{g}.tsv'
D={}
if os.path.exists(f):
    for l in open(f): n,c=l.rstrip('\n').split('\t'); D[n]=c
for l in sys.stdin:
    p=l.split()
    if not p: continue
    n=p[0] if p[0][0] in 'NPM' else L+p[0]
    assert len(p)>1,l
    D[n]=' '.join(dict.fromkeys(p[1:]))
k=lambda n:(n[0]=='M',int(''.join(x for x in n if x.isdigit())))
open(f,'w').write(''.join(f'{n}\t{D[n]}\n' for n in sorted(D,key=k)))
nums={int(n[1:]) for n in D if n[0]==L}; m=max(nums); print(len(D),'max',m,'missing',[i for i in range(1,m+1) if i not in nums])
