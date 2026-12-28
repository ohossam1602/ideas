import sys
B='/home/user/gmwork/games/095-return-of-the-obra-dinn/'
def edit(f,pairs):
    p=B+f;t=open(p,encoding='utf-8').read();bad=0
    for i,(a,b) in enumerate(pairs):
        n=t.count(a)
        if n!=1: print(f,'pair',i,'found',n,':',a[:90]);bad+=1;continue
        t=t.replace(a,b)
    if bad: print(f,'NOT WRITTEN');return
    open(p,'w',encoding='utf-8').write(t);print(f,'ok',len(pairs))
