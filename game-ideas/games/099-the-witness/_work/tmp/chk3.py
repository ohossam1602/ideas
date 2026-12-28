import json,re,sys
R={}
for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l);R[d['n']]=d
for a in sys.argv[1:]:
    n,_,rx=a.partition(':')
    d=R[n];t=' '.join(d['text'].split())
    print(f"\n[{n} {d['date']} {d['hours_then']}h {d['language']} len{len(t)}]")
    if not rx or len(t)<700: print(t[:2500]);continue
    last=-1
    for m in re.finditer(rx,t,re.I):
        if m.start()<last: continue
        s=max(0,m.start()-260);e=min(len(t),m.end()+330);last=e
        print('  ..',t[s:e])
    if last<0: print('  NO HIT')
