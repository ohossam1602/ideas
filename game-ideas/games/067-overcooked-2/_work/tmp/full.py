import re,glob,sys
D={}
for f in sorted(glob.glob('/home/user/gmwork/games/067-overcooked-2/_work/tmp/full-*.txt')):
    t=open(f,encoding='utf8',errors='replace').read()
    ms=list(re.finditer(r'(?m)^\[([NP]\d{1,3}) ',t))
    for i,m in enumerate(ms):
        D[m.group(1)]=t[m.start():ms[i+1].start() if i+1<len(ms) else len(t)]
for a in sys.argv[1:]:
    k,_,s=a.partition(':'); s=int(s or 0)
    print('=====',k,len(D.get(k,'')),'\n'+D.get(k,'?')[s:])
