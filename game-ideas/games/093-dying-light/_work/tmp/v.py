import sys,re,subprocess
# usage: v.py  ID:regex ...
import glob,os
txt={}
out=subprocess.run(['/usr/bin/python3','one.py','99999']+[a.split(':',1)[0] for a in sys.argv[1:]],capture_output=True,text=True).stdout
for b in re.split(r'\n(?=[NP]\d+ )',out):
    m=re.match(r'([NP]\d+) ',b)
    if m: txt[m[1]]=b.replace('\n',' ')
for a in sys.argv[1:]:
    i,r=a.split(':',1); t=txt.get(i,'')
    h=[t[max(0,m.start()-110):m.end()+130] for m in re.finditer(r,t,re.I)][:3]
    print('##',a,'->',' || '.join(h) if h else 'NONE: '+t[:200])
