import json,sys,re
R=json.load(open('/home/user/gmwork/games/083-split-fiction/_work/tmp/all.json'))
# args: K:regex
for a in sys.argv[1:]:
    k,p=a.split(':',1); t=R[k][1]
    ms=list(re.finditer(p,t,re.I))
    if not ms: print(k,'--NO--',p, '|', t[:150]); continue
    m=ms[0]; print(k,'..',t[max(0,m.start()-130):m.end()+170].replace('\n',' '),'..\n')
