import sys,json,re
raw=sys.argv[1]
rows={}
for l in open(raw,encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
for a in sys.argv[2:]:
    n,f,s,e=a.split(':')
    t=re.sub(r'\s+',' ',rows[n]['text'] if f=='t' else (rows[n].get('developer_answer') or ''))
    print(f"[{n} {f} {s}-{e} of {len(t)}] {t[int(s):int(e)]}\n")
