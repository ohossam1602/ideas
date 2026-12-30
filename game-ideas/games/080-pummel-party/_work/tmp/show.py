import re,sys
sys.path.insert(0,'/home/claude/gmwork/games/080-pummel-party/_work/tmp')
from counts import L,T
for a in sys.argv[1:]:
    k,side=a.split(':');R=re.compile(T[k],re.I);print('##',a)
    for r in L:
        if side!='B' and r['n'][0]!=side: continue
        m=R.search(r['text'])
        if m:
            t=r['text'].replace('\n',' ');print(r['n'],t[max(0,m.start()-32):m.end()+36])
