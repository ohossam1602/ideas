import json,re,sys
R=[json.loads(l) for l in open('/home/claude/gmwork/games/101-viewfinder/_work/reviews/raw.jsonl')]
w=int(sys.argv[1]); mx=int(sys.argv[2])
for p in sys.argv[3:]:
    hits=[(r,m) for r in R for m in list(re.finditer(p,r['text'],re.I))[:2]]
    print('=====',p,len({r['n'] for r,m in hits}))
    for r,m in hits[:mx]:
        s=r['text'];print('[%s %s]'%(r['n'],r['date'][:7]),re.sub(r'\s+',' ',s[max(0,m.start()-w):m.end()+w]))
