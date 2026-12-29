import sys; sys.path.insert(0,".")
import re,random
from count import D,L
side=sys.argv[1];key=sys.argv[2];n=int(sys.argv[3]);w=int(sys.argv[4])
rx=re.compile(L[key],re.I);H=[i for i,(a,d,l,t) in D.items() if a==side and rx.search(t)]
random.seed(93);S=sorted(random.sample(H,min(n,len(H))),key=lambda x:int(x[1:]))
print('##',key,side,len(H),'sample',len(S))
for i in S:
    t=D[i][3];m=rx.search(t);print(i,D[i][2][:2],t[max(0,m.start()-w):m.end()+w])
