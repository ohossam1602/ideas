import re,json,sys
R=json.load(open('/home/user/gmwork/games/083-split-fiction/_work/tmp/all.json'))
side=sys.argv[1]; w=int(sys.argv[2]); rx=re.compile(sys.argv[3],re.I); c=0
for k,(h,t) in R.items():
    if k[0]!=side: continue
    m=rx.search(t)
    if m:
        c+=1; print(k,':',t[max(0,m.start()-w):m.end()+w].replace('\n',' '))
print('TOTAL',c)
