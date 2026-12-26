import json,sys,re
def norm(s): return re.sub(r'\s+',' ',s.lower().replace('’',"'").replace('“','"').replace('”','"'))
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
for q in sys.argv[1:]:
    qn=norm(q); hit=[r for r in R if qn in norm(r['text'])]
    print('=== ',q,' -> ',len(hit))
    for r in hit[:4]:
        t=r['text']; k=norm(t).find(qn)
        print(r['n'],r['kind'],r['date'],'helpful',r['helpful'],'hrs_then',r['hours_then'],'hrs_total',r['hours_total'],r['language'],'| ...',t[max(0,k-200):k+len(q)+150].replace(chr(10),' '))
