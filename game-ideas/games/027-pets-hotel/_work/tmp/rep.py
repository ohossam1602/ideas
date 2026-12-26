# usage: rep.py FILE EDITS.txt   (blocks: <<<old===new>>>)
import sys,re
sys.stdout.reconfigure(encoding='utf-8')
p,e=sys.argv[1],sys.argv[2]
t=open(p,encoding='utf-8').read()
s=open(e,encoding='utf-8').read()
blocks=re.findall(r'<<<\n?(.*?)\n?===\n?(.*?)\n?>>>',s,re.S)
bad=0
for a,b in blocks:
    n=t.count(a)
    if n!=1:
        bad+=1; print('PROBLEM',n,'x:',a[:110].replace('\n',' / ')); continue
    t=t.replace(a,b)
open(p,'w',encoding='utf-8',newline='\n').write(t)
print(len(blocks)-bad,'of',len(blocks),'edits done;',len(t.split()),'words')
