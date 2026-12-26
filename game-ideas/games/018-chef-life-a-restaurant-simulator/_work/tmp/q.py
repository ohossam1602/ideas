import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
# args: num[=regex]  -> header + passage around regex (or start of text)
for a in sys.argv[1:]:
    n,_,rx=a.partition('=')
    r=rows[n]; t=re.sub(r'\s+',' ',r['text'])
    w=330
    if rx:
        m=re.search(rx,t,re.I)
        if m:
            s=max(0,m.start()-w//2); out=t[s:m.end()+w//2]
        else: out='(no match) '+t[:w*2]
    else: out=t[:600]
    print(f"[{n} {r['date'][:7]} {r['hours_then']:.0f}h {r['language'][:4]} h{r['helpful']}] {out}")
