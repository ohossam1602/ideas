import json,re,sys
rows={}
for l in open('/home/user/gmwork/games/081-it-takes-two/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
# args: N:regex
for a in sys.argv[1:]:
    n,rx=a.split(':',1)
    t=re.sub(r'\s+',' ',rows[n]['text'])
    hits=[m.start() for m in re.finditer(rx,t,re.I)]
    print('##',n,rows[n].get('date'),len(t),'hits',len(hits))
    last=-999
    for h in hits:
        if h-last<200: continue
        last=h
        print('   ..',t[max(0,h-160):h+260])
