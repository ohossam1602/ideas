import os,sys
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
E={}
def rep(f,old,new): E.setdefault(f,[]).append((old,new))


rep('02-content.md',"hamster wheels (patch note, March 2025) and cacti to climb (P223).","hamster wheels (patch note, February 2025), a western part (guide) with cacti to climb (P223), probably wreckage of the Yee Haw Zone (guess).")
rep('02-content.md',"At the western end, reach a table with the revolver: six perfect shots","At the end of the western part, reach a table with the revolver: six perfect shots")
rep('01-gameplay.md',"Several buyers never left the bunker: dark squirrel on dark plates (N27), unclear throw (N58), no hint how to save (N122).","Several buyers gave up at the bunker stage: dark squirrel on dark plates (N27), unclear throw (N58), saving not explained and the tutorial not worth repeating (N17).")
rep('06-sound-and-music.md',"(N26, N196, N268, N524, P134, P627, P769)","(N26, N196, N268, N524, P73, P134, P627, P769)")
rep('06-sound-and-music.md',"once the fight track stopping and restarting (P69).","and the fight track stopping and restarting (P69, P615, P852).")
rep('12-sources.md',"(official controls list, play time tables)","(play time tables)")
rep('12-sources.md',"and the PS5 and Switch 2 buttons gave nothing usable;","the PS5 and Switch 2 buttons and a return of the game to PS Plus gave nothing usable;")
bad=0; todo={}
for f,lst in E.items():
    p=os.path.join(base,f)
    raw=open(p,'rb').read(); bom=raw.startswith(b'\xef\xbb\xbf'); s=raw.decode('utf-8-sig')
    crlf='\r\n' in s; s=s.replace('\r\n','\n')
    for old,new in lst:
        n=s.count(old)
        if n!=1: print('NOT UNIQUE',f,n,old[:70]); bad+=1; continue
        s=s.replace(old,new)
    if crlf: s=s.replace('\n','\r\n')
    todo[p]=(('﻿' if bom else '')+s).encode('utf-8')
if bad: sys.exit('nothing written: %d problems'%bad)
for p,b in todo.items(): open(p,'wb').write(b)
print('written',len(todo),'files,',sum(len(v) for v in E.values()),'changes')
