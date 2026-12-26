# usage: rep.py FILE PAIRSFILE ; blocks "<<<old\n===\nnew\n>>>"; every old text must occur exactly once
import sys,re
f,p=sys.argv[1],sys.argv[2]
t=open(f,encoding='utf-8').read()
pairs=re.findall(r'<<<(.*?)\n===\n(.*?)\n>>>',open(p,encoding='utf-8').read(),re.S)
bad=0
for o,n in pairs:
    o=o.lstrip('\n')
    c=t.count(o)
    if c!=1: print('NOT CHANGED (%d): %s'%(c,o[:80])); bad+=1; continue
    t=t.replace(o,n)
open(f,'w',encoding='utf-8',newline='\n').write(t)
print(len(pairs)-bad,'changed,',bad,'not')
