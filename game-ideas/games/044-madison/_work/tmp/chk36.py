import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
print('other scripts:',[r['n'] for r in R if r.get('n') and re.search('벙커|バンカー|sığınak',r.get('text',''),re.I)])
