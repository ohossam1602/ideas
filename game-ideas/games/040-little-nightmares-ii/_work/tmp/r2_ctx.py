import json,re,sys
rows={}
for l in open('/home/user/gmwork/games/040-little-nightmares-ii/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
w=int(sys.argv[1]); rx=re.compile(sys.argv[2],re.I)
for n in sys.argv[3:]:
    r=rows[n]; t=' '.join(r['text'].split())
    ms=list(rx.finditer(t))
    out=[]; last=-1
    for m in ms[:4]:
        if m.start()<last: continue
        out.append(t[max(0,m.start()-w):m.end()+w]); last=m.end()+w
    print(n,r['date'],r['language'][:6],'v',r['helpful'],'|',' ## '.join(out) if out else 'NOHIT: '+t[:2*w])
