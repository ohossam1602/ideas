import sys
G='/home/claude/gmwork/games/080-pummel-party/'
def ed(f,pairs):
    s=open(G+f,encoding='utf-8').read();bad=0
    for o,n in pairs:
        c=s.count(o)
        if c!=1: print('!!',f,c,o[:90]);bad+=1;continue
        s=s.replace(o,n)
    open(G+f,'w',encoding='utf-8').write(s);print(f,len(pairs)-bad,'of',len(pairs))
