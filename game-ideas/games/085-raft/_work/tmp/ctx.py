import json,sys,re
R={}
for l in open('/home/user/gmwork/games/085-raft/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): R[r['n']]=r
a=sys.argv[1:]
for i in range(0,len(a),2):
    r=R[a[i]]; t=re.sub(r'\s+',' ',r['text'])
    print('=====',a[i],r['date'],r['language'],len(t))
    last=-1
    for m in re.finditer(a[i+1],t,re.I):
        if m.start()<last: continue
        s=max(0,m.start()-220);e=min(len(t),m.end()+330)
        print('  ..',t[s:e]); last=e
