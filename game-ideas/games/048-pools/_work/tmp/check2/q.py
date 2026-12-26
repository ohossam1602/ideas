import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open(r'D:/Omar Games/games/048-pools/_work/reviews/raw.jsonl',encoding='utf-8')]
def get(n):
    for r in R:
        if r['n']==n: return r
def grep(pat,kind=None,w=90,show=True):
    rx=re.compile(pat,re.I)
    out=[]
    for r in R:
        if kind and r['kind']!=kind: continue
        m=rx.search(r['text'])
        if m:
            out.append(r)
            if show:
                s=r['text'].replace('\n',' ')
                m=rx.search(s)
                a=max(0,m.start()-w); b=min(len(s),m.end()+w)
                print(r['n'],r['date'],'h=%.1f'%(r['hours_then'] or 0),'ref' if r['refunded'] else '',r['language'],'|',s[a:b])
    return out
