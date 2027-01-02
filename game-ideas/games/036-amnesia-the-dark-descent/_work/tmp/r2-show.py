import re,sys,subprocess
ids=sys.argv[1].split(','); pats=sys.argv[2] if len(sys.argv)>2 else None
out=subprocess.run(['/home/user/gmwork/tools/gm','reviews','036']+ids,capture_output=True,text=True).stdout
parts=re.split(r'\n(?=[NP]\d+ \()',out)
for p in parts:
    if not pats: print(p[:2500]);print('---');continue
    hits=[m.start() for m in re.finditer(pats,p,re.I)]
    print(p[:60].replace('\n',' '),'| len',len(p))
    last=-1000
    for h in hits:
        if h-last<250: continue
        last=h
        print('   ..',p[max(0,h-220):h+260].replace('\n',' '))
