import sys,os,json
here=os.path.dirname(os.path.abspath(__file__))
rows=[json.loads(l) for l in open(os.path.join(here,'..','reviews','raw.jsonl'),encoding='utf-8') if l.strip()]
idx={str(r['n']):r for r in rows}
for k in sys.argv[1:]:
    r=idx.get(k)
    if not r: print(k,'NOT FOUND'); continue
    print('[%s | %s | %sh | %s | helpful %s] %s'%(k,str(r['date'])[:10],r.get('hours_total'),r.get('language'),r.get('helpful'),r['text'].replace('\n',' ')[:900]))
    if r.get('developer_answer'): print('   DEV:',str(r['developer_answer'])[:500].replace('\n',' '))
