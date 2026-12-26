import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
def norm(s): return re.sub(r'\s+',' ',s.lower().replace('’',"'").replace('“','"').replace('”','"'))
for q in sys.argv[1:]:
    hits=[r for r in rows if norm(q) in norm(r['text'])]
    print('=== %s : %d hit(s)'%(q,len(hits)))
    for r in hits[:3]:
        t=norm(r['text']); i=t.find(norm(q))
        print(r['n'],r['date'],'votes',r['helpful'],'lang',r['language'],'h',r['hours_then'],'ref',r['refunded'])
        print('   ...',t[max(0,i-150):i+len(q)+200])
