import json,sys,re
R={json.loads(l)['n']:json.loads(l) for l in open('/home/claude/gmwork/games/101-viewfinder/_work/reviews/raw.jsonl')}
a=sys.argv[1:]
for i in range(0,len(a),2):
    t=re.sub(r'\s+',' ',R[a[i]]['text']);ms=list(re.finditer(a[i+1],t,re.I))
    print('[%s %s]'%(a[i],R[a[i]]['date'][:7]),' ... '.join(t[max(0,m.start()-130):m.end()+170] for m in ms[:3]) or 'NO HIT: '+t[:300]);print()
