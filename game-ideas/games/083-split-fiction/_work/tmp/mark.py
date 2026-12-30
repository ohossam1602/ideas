import json,re,sys,glob
R=json.load(open('/home/user/gmwork/games/083-split-fiction/_work/tmp/all.json'))
lang={k:(v[0].split('|')[2].strip()) for k,v in R.items()}
EN=['N14','N88','N105','N135','N137','N164','N181','N361','N389','N432','N441','N442','N509','N522','N526','N618','N636','N752','N761','N838','N842','N859','N980','P142','P252','P299','P352','P366','P505','P532','P596','P609','P614','P781','P808','P827','P963']
for k in EN: lang[k]='english'
for k in ['N221','N222','N569','P263','P496']: lang[k]='other'
def f(m):
    k=m.group(1)
    if k not in lang: print('UNKNOWN',k); return m.group(0)
    return k+('' if lang[k]=='english' else '°')
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    t=re.sub(r'(?<![A-Za-z0-9])([NP]\d{1,3})°?(?![\d])',f,s)
    open(p,'w',encoding='utf8').write(t); print(p,len(t.split()))
