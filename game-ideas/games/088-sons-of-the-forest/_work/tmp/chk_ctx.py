import json,re,sys
# usage: chk_ctx.py width ID:regex ID:regex ...
R={r['n']:r for r in map(json.loads,open('/home/user/gmwork/games/088-sons-of-the-forest/_work/reviews/raw.jsonl'))}
w=int(sys.argv[1])
for a in sys.argv[2:]:
    i,_,p=a.partition(':')
    r=R.get(i)
    if not r: print('##',i,'missing'); continue
    t=(r.get('text') or r.get('review') or '').replace('\n',' ')
    print('##',i,r['date'],r['hours_then'],r['language'],len(t),'/',p)
    if not p: print('   ',t[:w*4]); continue
    last=-9999;c=0
    for m in re.finditer(p,t,re.I):
        if m.start()-last<w: continue
        last=m.start(); c+=1
        print('   …'+t[max(0,m.start()-w):m.end()+w]+'…')
        if c>=4: break
    if c==0: print('    NO HIT; start:',t[:200])
