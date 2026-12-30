# usage: ed.py edits.txt ; blocks: @@ file \n old \n --> \n new \n (blank line = end is the next @@)
import sys,re
R='/home/user/gmwork/games/081-it-takes-two/'
t=open(sys.argv[1],encoding='utf-8').read()
bl=re.split(r'(?m)^@@ ',t)[1:]
txt={};bad=0;ok=0
for b in bl:
    f,rest=b.split('\n',1); f=f.strip()
    if '\n-->\n' not in rest: print('NO ARROW',rest[:80]); bad+=1; continue
    o,n=rest.split('\n-->\n',1); o=o.strip('\n'); n=n.strip('\n')
    if f not in txt: txt[f]=open(R+f,encoding='utf-8').read()
    c=txt[f].count(o)
    if c!=1: print('COUNT',c,f,'|',o[:110]); bad+=1; continue
    txt[f]=txt[f].replace(o,n); ok+=1
print('ok',ok,'bad',bad)
if bad==0 or '--force' in sys.argv:
    for f in txt: open(R+f,'w',encoding='utf-8').write(txt[f])
    print('written',list(txt))
else: print('nothing written')
