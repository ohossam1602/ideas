import json,re,os
B='/home/claude/gmwork/games/066-surgeon-simulator/_work/'
R=[json.loads(l) for l in open(B+'reviews/raw.jsonl')]
def est(s):
    a=sum(1 for c in s if ord(c)<128); return a/3.9+(len(s)-a)/1.6
tot=0;cut=[]
for k in ('negative','positive'):
    cur=[];t=0;i=1
    def flush():
        global tot
        open(B+f'tmp/r/{k[0]}{i:02d}.txt','w').write('\n'.join(cur)); print(k,i,len(cur),round(t))
    for r in R:
        if r['kind']!=k: continue
        s=re.sub(r'\s+',' ',r['text'])
        s2=re.sub(r'(.{1,6}?)\1{7,}',lambda m:m.group(1)*3+'~',s)
        s2=re.sub(r'[█▓▒░─│┌┐└┘⠀-⣿_=]{12,}','~',s2)
        if len(s2)<len(s)-200: cut.append((r['n'],len(s),len(s2)))
        L=f"{r['n']}|{r['date'][2:7]}|{r['hours_then']}h|{r['language'][:4]}{'|H'+str(r['helpful']) if r['helpful']>9 else ''}{'|REF' if r['refunded'] else ''}: {s2}"
        e=est(L)
        if t+e>21500: flush(); cur=[];t=0;i+=1
        cur.append(L);t+=e;tot+=e
    flush()
print(tot,cut)
