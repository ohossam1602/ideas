import json,sys
want=sys.argv[1:]
d={}
for l in open('_work/reviews/raw.jsonl'):
    r=json.loads(l); d[r['n']]=r
def g(k):
    if k in d: return d[k]
    for a in d:
        if str(a).lstrip('NP')==k: return d[a]
for w in want:
    r=g(w); 
    if not r: print(w,'??',list(d)[:3]); continue
    print(f"[{w}] {r['date'][:10]} {r['language']} {r['hours_total']}h: {' '.join(r['text'].split())}\n")
