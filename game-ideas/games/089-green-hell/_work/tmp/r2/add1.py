# add1.py: lines "N12 +a b -c": adds a b, removes c (a code may itself start with +: write ++a / -+a)
import sys
F={'N':'codes-neg.tsv','P':'codes-pos.tsv'}; D={k:[l.rstrip('\n').split('\t') for l in open(v)] for k,v in F.items()}
X={r[0]:r for v in D.values() for r in v}
for l in sys.stdin:
    a=l.split()
    if not a: continue
    c=X[a[0]][1].split()
    for x in a[1:]:
        if x[0]=='-': c=[y for y in c if y!=x[1:]]
        elif x not in c: c.append(x)
    if len(c)>1: c=[y for y in c if y!='0']
    X[a[0]][1]=' '.join(c) or '0'
for k,v in F.items(): open(v,'w').write('\n'.join('\t'.join(r) for r in D[k])+'\n')
