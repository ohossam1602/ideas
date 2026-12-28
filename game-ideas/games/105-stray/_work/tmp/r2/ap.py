# append/remove codes: lines "pr N14 N58" adds pr; "-pr N14" with leading ! : "!pr N14" removes
import sys,os
H=os.path.dirname(os.path.abspath(__file__)); D={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(H+'/'+f): n,c=l.rstrip('\n').split('\t'); D[n]=c.split()
k=0
for l in sys.stdin:
    p=l.split()
    if not p: continue
    for n in p[1:]:
        c=p[0]
        if c[0]=='!':
            assert c[1:] in D[n],(n,c); D[n].remove(c[1:]); k+=1
        elif c not in D[n]:
            D[n].append(c); k+=1
            for z in('0',):
                if z in D[n]: D[n].remove(z)
key=lambda n:(n[0]=='M',int(''.join(x for x in n if x.isdigit())))
for f,L in(('codes-neg.tsv','N'),('codes-pos.tsv','P')):
    open(H+'/'+f,'w').write(''.join(f"{n}\t{' '.join(D[n])}\n" for n in sorted((n for n in D if (L in n if L=='P' else 'P' not in n)),key=key)))
print('changes',k,'total',len(D))
