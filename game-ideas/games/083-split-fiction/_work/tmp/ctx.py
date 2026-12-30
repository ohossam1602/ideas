import re,json,sys
R=json.load(open('/home/user/gmwork/games/083-split-fiction/_work/tmp/all.json'))
w=int(sys.argv[1]); n=int(sys.argv[2])
for pat in sys.argv[3:]:
    rx=re.compile(pat,re.I); hits=[]
    for k,(h,t) in R.items():
        ms=list(rx.finditer(t))
        if ms: hits.append((k,h,t,ms))
    print('\n###',pat,len(hits),'N',sum(h[0][0]=='N' for h in hits))
    for k,h,t,ms in hits[:n]:
        m=ms[0]; s=max(0,m.start()-w); e=min(len(t),m.end()+w)
        lang=h.split('|')[2].strip() if h.count('|')>=2 else ''
        print(f'{k}({lang}): ..{t[s:e]}..')
