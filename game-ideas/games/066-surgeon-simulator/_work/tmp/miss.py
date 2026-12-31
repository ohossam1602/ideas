import re,sys
sys.path.insert(0,'/home/claude/gmwork/games/066-surgeon-simulator/_work/tmp')
from cnt import R,T
side,tag,pat,w=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
n=0
for k,r in R.items():
    if k[0]==side and tag not in T[k]:
        t=re.sub(r'\s+',' ',r['text']); m=re.search(pat,t,re.I)
        if m: n+=1; print(k+':',t[max(0,m.start()-w):m.end()+w])
print('missing hits',n)
