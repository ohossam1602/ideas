# prints passages of single reviews: ex.py WIDTH "N1:regex" "P2:regex" ...
import json,sys,re
D={}
for l in open('/home/claude/gmwork/games/093-dying-light/_work/reviews/raw.jsonl'):
    r=json.loads(l); D[r['n']]=r
w=int(sys.argv[1])
for a in sys.argv[2:]:
    n,rx=a.split(':',1); t=D[n]['text']; r=D[n]; last=-9999; k=0
    for m in re.finditer(rx,t,re.I):
        if m.start()<last+w: continue
        last=m.start(); k+=1
        if k>4: break
        print(f"{n} {r['date'][:7]} | {t[max(0,m.start()-w):m.end()+w]}")
    if not k: print(n,'NO HIT; len',len(t), t[:300])
