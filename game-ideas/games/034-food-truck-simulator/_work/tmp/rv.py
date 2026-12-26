import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
R={}
for line in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(line); R[r['n']]=r
W=int(sys.argv[1]); pat=sys.argv[2]
for k in sys.argv[3:]:
    r=R.get(k)
    if not r: print(k,'missing'); continue
    t=re.sub(r'\s+',' ',r['text'])
    if pat!='-':
        hits=[m.start() for m in re.finditer(pat,t,re.I)]
        if hits:
            out=[]; last=-1
            for h in hits[:3]:
                if h<last: continue
                out.append(t[max(0,h-W//3):h+W*2//3]); last=h+W*2//3
            t=' ... '.join(out)
        else: t=t[:W]
    else: t=t[:W]
    print(k,r['date'],r['hours_then'],r['language'][:4],'|',t)
