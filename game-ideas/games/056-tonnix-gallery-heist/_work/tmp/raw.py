import sys,gzip,hashlib,re,os,glob
sys.stdout.reconfigure(encoding='utf-8')
C='D:/Omar Games/tools/state/cache/'
def raw(u):
    for v in (u,u.rstrip('/'),u.rstrip('/')+'/'):
        p=C+hashlib.sha1(v.encode()).hexdigest()+'.gz'
        if os.path.exists(p): return gzip.decompress(open(p,'rb').read()).decode('utf-8','replace')
    return None
def addr(k):
    f=[x for x in glob.glob('pages/*') if k in x][0]
    return re.search(r'ADDRESS: (\S+)',open(f,encoding='utf-8').read()).group(1)
for k in ('pcgamer-com-games-sports','pcgamer-com-deceive'):
    u=addr(k); t=raw(u); print('==',u,None if t is None else len(t))
    if t:
        for m in list(re.finditer(r'ratingValue|"score"|review-score|\b82\b',t))[:12]:
            print('   ',re.sub(r'\s+',' ',t[max(0,m.start()-90):m.end()+110]))
