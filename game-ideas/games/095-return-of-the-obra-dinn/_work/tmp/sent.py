import re,sys,glob,json
sys.path.insert(0,'.')
pat=re.compile(sys.argv[1],re.I); which=sys.argv[2]; mx=int(sys.argv[3]); lo=int(sys.argv[4]) if len(sys.argv)>4 else 40; hi=int(sys.argv[5]) if len(sys.argv)>5 else 230
n=0
txt=''
for f in sorted(glob.glob('full/*.txt')):
    txt+=open(f).read()+'\n'
for m in re.finditer(r'^\[([NP]\d+)\|([^\]]*)\] (.*)$',txt,re.M):
    k,meta,t=m.groups()
    if k[0] not in which: continue
    if '|en' not in '|'+meta: continue
    for s in re.split(r'(?<=[.!?])\s+',t):
        if lo<=len(s)<=hi and pat.search(s):
            print(k,':',s); n+=1
            if n>=mx: sys.exit()
