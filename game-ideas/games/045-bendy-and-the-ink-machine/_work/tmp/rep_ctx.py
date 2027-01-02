import json,re,sys
base='/home/user/gmwork/games/045-bendy-and-the-ink-machine/'
R={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): R[r['n']]=r
W=int(sys.argv[1])
for a in sys.argv[2:]:
    n,_,rx=a.partition('=')
    r=R[n]; t=r['text'].replace('\n',' ')
    print(f"## {n} {r['date']} {r['language']} votes {r['helpful']} len {len(t)}")
    if not rx: print('   ',t[:W*4]); continue
    last=-1; k=0
    for m in re.finditer(rx,t,re.I):
        if m.start()<last: continue
        print('   ..',t[max(0,m.start()-W):m.end()+W]); last=m.end()+W; k+=1
        if k>=3: break
    if not k: print('    NO HIT:',t[:W*3])
