import re,json,sys
R=json.load(open('/home/user/gmwork/games/083-split-fiction/_work/tmp/all.json'))
side=sys.argv[1]; n=int(sys.argv[2]); rx=re.compile(sys.argv[3],re.I); out=0
for k,(h,t) in R.items():
    if side!='*' and k[0]!=side: continue
    for s in re.split(r'(?<=[.!?。！？])\s*|\n',t):
        if rx.search(s) and 25<len(s)<230:
            print(k,h.split('|')[2].strip()[:3],':',s.strip()); out+=1; break
    if out>=n: break
