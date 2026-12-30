import re,sys
sys.path.insert(0,'/home/user/gmwork/games/078-wobbly-life/_work/tmp')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from read_counts import out,T,P
key=sys.argv[1]; W=int(sys.argv[2]); mod=int(sys.argv[3]) if len(sys.argv)>3 else 1
rx=re.compile([v for k,v in T.items() if k.startswith(key)][0],re.I)
ex=set().union(*[s for k,v in out.items() if key.startswith(k) or k.startswith(key) for s in v.values()]) 
i=0
for d in P:
    t=' '.join(d['text'].split())
    ms=list(rx.finditer(t))
    if ms and d['n'] not in ex:
        i+=1
        if i%mod==0:
            print(d['n'],'|',' … '.join(t[max(0,m.start()-W):m.end()+W] for m in ms[:3]))
print('counted',i)
