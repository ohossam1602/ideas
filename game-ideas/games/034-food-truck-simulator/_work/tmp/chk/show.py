import sys,os,json
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'r.py'),encoding='utf-8').read())
for k in sys.argv[1:]:
    r=D.get(k)
    if not r: print(k,'NOT FOUND'); continue
    print(f"== {k} {r['kind']} {r['date']} h_then={r['hours_then']} h_tot={r['hours_total']} {r['language']} helpful={r['helpful']} ref={r['refunded']}\n{r['text']}\n")
