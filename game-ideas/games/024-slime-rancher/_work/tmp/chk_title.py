import re,glob,collections
pages={}
for f in glob.glob('_work/pages/*'):
    with open(f,encoding='utf-8',errors='ignore') as h: t=h.read()
    if t.startswith('ADDRESS:'):
        a=t.split('\n',1)[0].split(':',1)[1].strip().rstrip('/')
        m=re.search(r'^# +(.+)$',t,re.M)
        pages[a]=(m.group(1) if m else t[200:260].replace('\n',' '), len(t))
src=open('12-sources.md',encoding='utf-8').read()
cur=''
for line in src.split('\n'):
    if line.startswith('## '): cur=line
    if cur.startswith(('## 8','## 9')): continue
    for u in re.findall(r"https?://[^\s|]+",line):
        u=u.rstrip('.,;').rstrip('/')
        if u in pages:
            title,n=pages[u]
            if not re.search(r'slime|rancher|monomi',title,re.I) or n<900:
                print(n, u[:90], '=>', title[:90])
