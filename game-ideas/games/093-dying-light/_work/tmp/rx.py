import json,re,sys
R={}
for l in open('/home/claude/gmwork/games/093-dying-light/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); R[d['n']]=d
for a in sys.argv[1:]:
    n,_,pat=a.partition('=')
    d=R[n]; t=re.sub(r'\s+',' ',d['text'])
    print('##',n,d['date'],d['language'],len(t))
    if not pat: print(t); continue
    last=-1
    for m in re.finditer(pat,t,re.I):
        if m.start()<last: continue
        s=max(0,m.start()-250); last=m.end()+350; print('  ..',t[s:last])
