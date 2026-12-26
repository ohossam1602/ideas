import re,sys,io
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/010-lawn-mowing-simulator/'
req={}
for l in open(base+'_work/requests.tsv',encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if len(p)>=4 and p[1]=='OK' and p[3]:
        req[p[2]]=p[3]
def norm(u): return u.rstrip('/').replace('http://','https://').replace('&amp;','&')
nreq={norm(k):v for k,v in req.items()}
for line in open(base+'12-sources.md',encoding='utf-8'):
    urls=re.findall(r'https?://[^ |;)]+',line)
    if not urls: continue
    cells=[c.strip() for c in line.split('|')]
    label=cells[1] if len(cells)>1 else ''
    what=cells[-2] if len(cells)>3 else ''
    for u in urls:
        f=nreq.get(norm(u))
        title=''
        if f:
            try:
                with open(base+'_work/pages/'+f,encoding='utf-8',errors='replace') as fh:
                    for l2 in fh:
                        if l2.startswith('# '): title=l2[2:].strip(); break
            except Exception as e: title='ERR '+str(e)
        print(f'{label[:30]} | {what[:40]} | {u[:70]} | {"NOFILE" if not f else title[:80]}')
