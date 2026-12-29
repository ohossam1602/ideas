import sys,re
# usage: ed.py file <<< "old\n=>\nnew\n---\n..."
f=sys.argv[1];t=open(f).read()
for b in sys.stdin.read().split('\n---\n'):
    if '\n=>\n' not in b: continue
    a,c=b.split('\n=>\n');a=a.strip('\n');c=c.strip('\n')
    n=t.count(a)
    if n!=1: print('NOT DONE',n,a[:70]);continue
    t=t.replace(a,c)
open(f,'w').write(t)
