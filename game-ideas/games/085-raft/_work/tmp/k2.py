import json,re,sys
R={}
for l in open('/home/user/gmwork/games/085-raft/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l)
    R[str(d.get('n'))]=d
def txt(d):
    for k in ('text','review','t'):
        if k in d: return d[k]
    return str(d)
args=sys.argv[1:]
W=260
for a in args:
    n,_,rx=a.partition(':')
    d=R.get(n)
    if not d: print(n,'NONE');continue
    t=txt(d).replace('\n',' ')
    meta={k:v for k,v in d.items() if k not in('text','review','t')}
    print('##',n,str(meta)[:160],len(t))
    if not rx: print(t[:6000]); continue
    last=-1;c=0
    for m in re.finditer(rx,t,re.I):
        if m.start()<last: continue
        s=max(0,m.start()-W);e=min(len(t),m.end()+W);last=e;c+=1
        print('  …',t[s:e])
        if c>=6: break
    if c==0: print('  no hit')
