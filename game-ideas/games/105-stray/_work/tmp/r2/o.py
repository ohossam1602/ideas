import json,re,sys
R={r['n']:r for r in json.load(open('all.json'))}
for a in sys.argv[1:]:
    n,_,rx=a.partition(':'); r=R[n]; t=re.sub(r'\s+',' ',r['text'])
    if rx:
        m=re.search(rx,t,re.I); t=t[max(0,m.start()-130):m.end()+170] if m else 'NOT FOUND '+t[:150]
    print(n,r['language'],r['date'][:7],f"{r['hours_then'] or 0:.0f}h",r['helpful'],'|',t[:520])
