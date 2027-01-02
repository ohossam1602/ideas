# small helper: exact replacements, each old text must occur exactly once
import sys
B='/home/user/gmwork/games/046-bramble-the-mountain-king/'
def edit(f,pairs):
    s=open(B+f,encoding='utf-8').read(); bad=0
    for a,b in pairs:
        c=s.count(a)
        if c!=1: print('!!',f,c,'x:',a[:90]); bad+=1; continue
        s=s.replace(a,b)
    open(B+f,'w',encoding='utf-8',newline='\n').write(s); print(f,len(pairs)-bad,'done',bad,'failed')
