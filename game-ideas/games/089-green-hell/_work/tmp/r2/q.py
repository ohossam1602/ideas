# q.py: N12:regex ... prints meta and surrounding text
import json,re,sys
R={r['n']:r for r in json.load(open('all.json'))}
for a in sys.stdin:
    a=a.strip()
    if not a: continue
    n,_,rx=a.partition(' '); r=R[n]; t=re.sub(r'\s+',' ',r['text'])
    h=r['hours_then'] if r.get('hours_then') is not None else r['hours_total']
    m=re.search(rx,t,re.I) if rx else None
    s=t[max(0,m.start()-60):m.end()+170] if m else 'NOHIT '+t[:200]
    print(f"{n} | {h} h, {r['date'][:10]}, {r['language']}, {r['helpful']}{', REF' if r['refunded'] else ''} | {s}")
