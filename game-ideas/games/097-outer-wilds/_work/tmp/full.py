import json,sys,re
rows={}
for l in open('reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l); rows[r['n']]=r
for n in sys.argv[1:]:
    r=rows[n]; print('[%s|%s|%s|%s]'%(n,r['date'][:7],r['hours_then'],r['language'])); print(re.sub(r'\n\s*\n+','\n',r['text']).strip()); print()
