import json,re,sys
R=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
R=[r for r in R if r['text'].strip()]
P=[r for r in R if r['kind']=='positive'];N=[r for r in R if r['kind']=='negative']
which,rx,w,grp=sys.argv[2],sys.argv[3],int(sys.argv[4]),{'p':P,'n':N,'a':R}[sys.argv[2]]
c=0
for r in grp:
    ms=list(re.finditer(rx,r['text'],re.I))
    if ms:
        c+=1
        if w: print(r['n'],r['date'][:7],r['language'][:5],'|',' // '.join(r['text'][max(0,m.start()-w):m.end()+w].replace('\n',' ') for m in ms[:4]))
print('TOTAL',c,'of',len(grp))
