# fix.py  stdin: "N12 +code -code" : adds / removes codes, keeps the rest
import sys
F={}
for k,f in(('N','tmp/r2/codes-neg.tsv'),('P','tmp/r2/codes-pos.tsv')):
    F[k]=(f,[l.rstrip('\n').split('\t') for l in open(f)])
D={n:(k,i) for k,(f,L) in F.items() for i,(n,c) in enumerate(L)}
a=0
for l in sys.stdin:
    p=l.split()
    if not p: continue
    k,i=D[p[0]]; c=F[k][1][i][1].split()
    for x in p[1:]:
        s,y=x[0],x[1:]
        if s=='=': c=[z for z in c if z!=y]
        elif x not in c: c.append(x); a+=1
    if len(c)>1: c=[z for z in c if z!='0']
    F[k][1][i][1]=' '.join(c) or '0'
for f,L in F.values(): open(f,'w').write(''.join('\t'.join(x)+'\n' for x in L))
print('added',a)
