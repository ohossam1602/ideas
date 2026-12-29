# adds the main code where a part is coded, removes doubles; +g is the older name of +G
F=('codes-neg.tsv','codes-pos.tsv')
PAR={'ts':'tb','bd':'tb','le':'wd'}|{f'm{i}':'ml' for i in range(1,6)}|{f'b{i}':'bu' for i in range(1,10)}
for f in F:
    L=[l.rstrip('\n').split('\t') for l in open(f)]; k=0
    for r in L:
        c=[]; 
        for x in r[1].split():
            x={'+g':'+G','+I':'+in'}.get(x,x)
            if x not in c: c.append(x)
        for x in list(c):
            m=PAR.get(x)
            if m and m not in c: c.append(m); k+=1; print(r[0],x,'->',m,end='; ')
        r[1]=' '.join(c)
    open(f,'w').write('\n'.join('\t'.join(r) for r in L)+'\n'); print(f,k)
