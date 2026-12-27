# usage: chk1_win.py width maxhits REGEX [ids...]  ; prints windows around regex in raw reviews
import re,json,sys
base='/home/user/gmwork/games/098-superliminal/'
w=int(sys.argv[1]); m=int(sys.argv[2]); rx=re.compile(sys.argv[3],re.I|re.S); ids=set(sys.argv[4:])
n=0
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l)
    if not d.get('n'): continue
    if ids and d['n'] not in ids: continue
    t=(d.get('text') or '').replace('\n',' / ')
    hs=list(rx.finditer(t))
    if not hs: continue
    n+=1
    if n>m: continue
    out=[];last=-1
    for h in hs[:6]:
        a=max(0,h.start()-w); b=min(len(t),h.end()+w)
        if a<=last: a=last
        if b<=last: continue
        out.append(t[a:b]); last=b
    print(f"[{d['n']} {d['date']} {d['language'][:4]} len{len(t)}] "+' … '.join(out))
print('== reviews hit:',n)
