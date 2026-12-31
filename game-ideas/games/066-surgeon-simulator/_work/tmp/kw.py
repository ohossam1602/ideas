import sys,re
sys.path.insert(0,'/home/claude/gmwork/games/066-surgeon-simulator/_work/tmp')
from cnt import R
w=int(sys.argv[1]); pat=re.compile(sys.argv[2],re.I)
only=sys.argv[3] if len(sys.argv)>3 else ''
h=[k for k in R if pat.search(R[k]['text']) and (not only or k[0]==only)]
print(sys.argv[2][:60],'| hits',len(h),'N',sum(k[0]=='N' for k in h),'P',sum(k[0]=='P' for k in h))
for k in sorted(h,key=lambda k:(k[0],int(k[1:]))):
    t=re.sub(r'\s+',' ',R[k]['text']); ms=list(pat.finditer(t))[:2]
    print(' ',k,R[k]['date'][:4],' // '.join(t[max(0,m.start()-w):m.end()+w] for m in ms))
