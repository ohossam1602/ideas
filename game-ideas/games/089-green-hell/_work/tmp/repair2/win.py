import json,re,sys
exec(open('show.py').read().split("m=int")[0])
w=int(sys.argv[1])
for l in sys.stdin:
    l=l.strip()
    if not l: continue
    n,rx=l.split(' ',1); t=re.sub(r'\s+',' ',R[n]['text']); out=[]; end=-1
    for m in re.finditer(rx,t,re.I):
        if m.start()<end: continue
        a,b=max(0,m.start()-w),m.end()+w; end=b; out.append(t[a:b])
    print(f"{n} [{' '.join(x for x in C[n] if x[0]!='+')}] "+(' || '.join(out[:3]) or 'NOHIT'))
