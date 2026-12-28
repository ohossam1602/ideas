import json,re,sys
R={r['n']:r for r in json.load(open('all.json'))}
nz=lambda s:re.sub(r'\s+',' ',s.replace('’',"'").replace('“','"').replace('”','"'))
for l in sys.stdin:
    l=l.rstrip('\n')
    if not l: continue
    n,q=l.split('|',1); r=R[n]; t=nz(r['text']); h=r['hours_then'] or r['hours_total']
    ok=nz(q) in t
    print('OK ' if ok else 'NO ',n,f"{h:.0f} h, {r['date'][:7]}, {r['language']}, {r['helpful']} helpful",'' if ok else '<<'+q)
