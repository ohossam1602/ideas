D='/home/user/gmwork/games/088-sons-of-the-forest/'
def run(f,pairs):
    t=open(D+f,encoding='utf-8').read(); bad=0
    for o,n in pairs:
        c=t.count(o)
        if c!=1: print('!!',f,c,o[:90]); bad+=1; continue
        t=t.replace(o,n)
    open(D+f,'w',encoding='utf-8').write(t); print(f,len(pairs)-bad,'of',len(pairs))
