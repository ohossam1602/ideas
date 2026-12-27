import sys
B='/home/user/gmwork/games/098-superliminal/'
def ed(f,pairs):
    p=B+f;t=open(p,encoding='utf-8').read();bad=0
    for a,b in pairs:
        n=t.count(a)
        if n!=1: print('!!',f,n,'x',a[:90]); bad+=1; continue
        t=t.replace(a,b)
    open(p,'w',encoding='utf-8').write(t);print(f,len(pairs)-bad,'of',len(pairs))
exec(open(sys.argv[1],encoding='utf-8').read())
