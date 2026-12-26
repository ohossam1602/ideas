import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8') if l.strip()]
def show(pat, width=200, n=8):
    rx=re.compile(pat,re.I)
    hits=[d for d in R if rx.search(d['text'])]
    neg=sum(1 for d in hits if d['kind']=='negative')
    print(f'== {pat}: {len(hits)} hits ({neg} neg, {len(hits)-neg} pos)')
    for d in hits[:n]:
        t=d['text']; m=rx.search(t); s=max(0,m.start()-width); print(d['n'],d['language'],d['helpful'], t[s:m.end()+width].replace('\n',' '))
for a in sys.argv[1:]:
    p,_,n=a.partition('@@'); show(p, 160, int(n or 6))
