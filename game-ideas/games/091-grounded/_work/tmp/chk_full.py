import json,re,sys
base='/home/user/gmwork/games/091-grounded/_work/'
a,b=int(sys.argv[1]),int(sys.argv[2]); want=sys.argv[3:]
D={}
for l in open(base+'reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l)
    if d['n'] in want: D[d['n']]=d
for n in want:
    d=D[n]; t=re.sub(r'\s+',' ',d.get('text') or d.get('review') or '')
    print(f"[{n} {d.get('date','')} len={len(t)}] {t[a:b]}\n")
