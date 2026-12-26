import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
x=[(r.get('n'),r['date']) for r in rows if r.get('n') and re.search(r'\bdlc\b|maxwell',r.get('text',''),re.I) and r['date']<'2023-10-26']
print(x)
