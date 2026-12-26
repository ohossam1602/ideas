import json,re
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n')]
m=re.compile(r'\bQ[ -]?siren|\bQ2B\b|federal ?Q\b|wind[ -]?up|\bthe Q\b|\bQ[ -]?horn|\bQ2\b|Q-?Sirene',re.I)
hit=[r['n'] for r in rows if m.search(r['text'])]
print(len(hit),hit)
