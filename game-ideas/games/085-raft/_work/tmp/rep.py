# rep.py edits-file : applies (file, old, new); each old text must stand exactly once; writes nothing when one fails
import sys
D='/home/user/gmwork/games/085-raft/'
ns={}
exec(open(sys.argv[1],encoding='utf-8').read(),ns)
T={}; bad=0
for f,a,b in ns['E']:
    if f not in T: T[f]=open(D+f,encoding='utf-8').read()
    c=T[f].count(a)
    if c!=1: print('COUNT',c,f,'|',a[:100]); bad+=1; continue
    T[f]=T[f].replace(a,b)
if bad: print('nothing written'); sys.exit(1)
for f in T: open(D+f,'w',encoding='utf-8').write(T[f])
print('ok',len(ns['E']),'edits in',len(T),'files')
