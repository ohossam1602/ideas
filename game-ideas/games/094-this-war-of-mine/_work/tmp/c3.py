import io,contextlib,re,sys
sys.path.insert(0,'/home/claude/gmwork/games/094-this-war-of-mine/_work/tmp')
with contextlib.redirect_stdout(io.StringIO()):
    from c2 import D,R
ks=sorted([k for k in D if k in R and len(R[k]['text'])<=1200 and k not in ('P382','P645','P841','N380')],key=lambda x:(x[0],int(x[1:])))
out='';parts=[]
for k in ks:
    w=' '.join(f"{a}:{b}" for a,b in D[k])
    s=f"## {k} {R[k]['date']} [{w}] {R[k]['text']}\n"
    if len((out+s).encode())>29000: parts.append(out); out=''
    out+=s
parts.append(out)
n=int(sys.argv[1]); print(parts[n] if n<len(parts) else 'END'); 
if n==0: print(len(parts))
