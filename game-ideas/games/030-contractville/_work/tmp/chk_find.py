import json,re,sys
R=[json.loads(l) for l in open(r'D:\Omar Games\games\030-contractville\_work\reviews\raw.jsonl',encoding='utf-8')]
def show(pats,n=4,w=220):
    for p in pats:
        rx=re.compile(p,re.I|re.S)
        hits=[r for r in R if rx.search(r['text'])]
        print('=== %s -> %d hits'%(p,len(hits)))
        for r in hits[:n]:
            m=rx.search(r['text']); s=max(0,m.start()-w//2)
            t=r['text'][s:m.end()+w//2].replace('\n',' ')
            print('  [%s %s %sh helpful %s %s] %s'%(r['n'],r['date'],r['hours_then'],r['helpful'],r['language'],t))
if __name__=='__main__':
    n=4
    a=sys.argv[1:]
    if a and a[0].startswith('-n'): n=int(a[0][2:]); a=a[1:]
    show(a,n)
