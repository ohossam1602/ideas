# rep.py FILE PAIRS.txt : exact replacements; pairs separated by a line =====, old and new separated by a line ----->
import sys
sys.stdout.reconfigure(encoding='utf-8')
f,p=sys.argv[1:3]
t=open(f,encoding='utf-8').read(); raw=open(p,encoding='utf-8').read().rstrip('\n')
n=0
for pair in raw.split('\n=====\n'):
    if '\n----->\n' not in pair: print('BAD PAIR',pair[:80]); continue
    old,new=pair.split('\n----->\n',1)
    c=t.count(old)
    if c!=1: print('FOUND',c,'times:',old[:100]); continue
    t=t.replace(old,new); n+=1
open(f,'w',encoding='utf-8',newline='\n').write(t); print(n,'replaced in',f)
