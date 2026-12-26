import sys,json,re
raw=sys.argv[1]; ids=sys.argv[2].split(','); lim=int(sys.argv[3]); dlim=int(sys.argv[4]) if len(sys.argv)>4 else 300
rows={}
for l in open(raw,encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
for n in ids:
    r=rows[n]
    t=re.sub(r'\s+',' ',r['text'])
    d=re.sub(r'\s+',' ',r.get('developer_answer') or '')
    print(f"[{n}] {r['date']} {r['language']} {r['hours_then']}h/{r['hours_total']}h votes{r['helpful']} ref{int(bool(r['refunded']))} EA{int(bool(r['early_access']))} len{len(t)}: {t[:lim]}{'…' if len(t)>lim else ''}")
    if d and dlim: print(f"    DEV: {d[:dlim]}{'…' if len(d)>dlim else ''}")
