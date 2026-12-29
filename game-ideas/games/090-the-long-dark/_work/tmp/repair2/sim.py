import re,glob,math,collections
G='/home/claude/run/game-ideas/games/090-the-long-dark/'
S=[]
stop=set("the a an of to in and is it for on with that by as at or be are one not no from its this which who was has have but so than then can all since after only into out more what when how there they their his her".split())
for f in sorted(glob.glob(G+'[01]*.md')):
    if '12-sources' in f: continue
    for i,l in enumerate(open(f),1):
        if re.match(r'\| \d+\. .*%',l): continue
        for s in re.split(r'(?<=[.;:!?])\s+|\s\|\s',l):
            w=set(x for x in re.findall(r"[a-z0-9]+",s.lower()) if x not in stop)
            if len(w)>=5: S.append((f.split('/')[-1][:2],i,s.strip(),w))
df=collections.Counter(w for x in S for w in x[3]);N=len(S)
idf={w:math.log(N/c) for w,c in df.items()}
inv=collections.defaultdict(list)
for k,x in enumerate(S):
    for w in x[3]:
        if df[w]<60: inv[w].append(k)
sc=collections.Counter()
for w,L in inv.items():
    for a in range(len(L)):
        for b in range(a+1,len(L)): sc[(L[a],L[b])]+=idf[w]
T=[sum(idf[w] for w in x[3]) for x in S]
out=[]
for (a,b),v in sc.items():
    r=v/min(T[a],T[b])
    if r>.5 and v>18: out.append((r,v,a,b))
out.sort(key=lambda t:-t[1])
for r,v,a,b in out[:110]:
    A,B=S[a],S[b]
    if A[0]=='02'==B[0]: continue
    print(f"{r:.2f} {A[0]}:{A[1]} {A[2][:170]}\n     {B[0]}:{B[1]} {B[2][:170]}")
