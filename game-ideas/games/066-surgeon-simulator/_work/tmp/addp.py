import re
A={'m':'68 582 314 1070 821 901','t':'27 179 848 649','d':'332 385 234 252','a':'786 923','e':'27 179 45 577 649 385','f':'329 139','u':'25 179 122 577 649 993',
'v':'48 605 665 577 786 453 848 316','k':'163 510 577 316 955','r':'490 510 955 583 45 1037','s':'25 329 821 844 371','$':'45 163 181 684 813 829 1037 827 934 781',
'n':'181 442 48 517 786 909 992 141 189 821 874','g':'652 786 821 445 31'}
f='_work/tags.txt'; L=open(f).read().split('\n'); n=0
for i,l in enumerate(L):
    m=re.match(r'P(\d+) (.*)',l)
    if not m: continue
    t=m[2].split()
    for k,v in A.items():
        if m[1] in v.split() and k not in t: t.append(k); n+=1
    if len(t)>1 and '-' in t: t.remove('-')
    L[i]='P%s %s'%(m[1],' '.join(t))
open(f,'w').write('\n'.join(L)); print(n)
