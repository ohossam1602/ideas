import json,sys,re
ids=sys.argv[1].split(',');pat=sys.argv[2];w=int(sys.argv[3]) if len(sys.argv)>3 else 200
d={}
for l in open('/home/user/gmwork/games/036-amnesia-the-dark-descent/_work/reviews/raw.jsonl'):
    r=json.loads(l); d[r['n']]=r
for i in ids:
    t=d[i]['text'];print('##',i,d[i]['language'],len(t));last=-10**9
    for m in re.finditer(pat,t,re.I):
        if m.start()-last<w: continue
        last=m.start();print('   ..',t[max(0,last-w):last+w].replace('\n',' '))
