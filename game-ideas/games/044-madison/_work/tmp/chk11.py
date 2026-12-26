import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
for n in ['N307','P577','P773','N350','N202','N406']:
    r=rows.get(n)
    if r: print('==',n,r['date'],r['language'],r['hours_then'],'h |',r['text'].replace('\n',' / ')[:2600]); print()
