import json,re,sys,glob
R=json.load(open('/home/user/gmwork/games/083-split-fiction/_work/tmp/all.json'))
lang={k:(v[0].split('|')[2].strip()) for k,v in R.items()}
def f(m):
    k=m.group(1)
    if k not in lang: print('UNKNOWN',k); return m.group(0)
    return k+('' if lang[k]=='english' else '°')
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    t=re.sub(r'(?<![A-Za-z0-9])([NP]\d{1,3})°?(?![\d])',f,s)
    open(p,'w',encoding='utf8').write(t); print(p,len(t.split()))
