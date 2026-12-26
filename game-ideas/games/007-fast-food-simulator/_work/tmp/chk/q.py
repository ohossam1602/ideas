import json,sys,re
rows=[json.loads(l) for l in open('../../reviews/raw.jsonl',encoding='utf-8')]
def norm(s): return re.sub(r'\s+',' ',s.replace('’',"'").replace('“','"').replace('”','"')).lower()
for q in sys.argv[1:]:
    h=[r for r in rows if norm(q) in norm(r['text'])]
    print('Q:',q,'->',len(h))
    for r in h[:2]:
        t=norm(r['text']); i=t.find(norm(q)); print('   ',r['n'],r['date'],'help',r['helpful'],r['kind'],'h',r['hours_then'],':',t[max(0,i-200):i+len(q)+150])
