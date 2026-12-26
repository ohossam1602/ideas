import json,re
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rows={r['n']:r for r in rows if r.get('n')}
m=re.compile(r'\bQ[ -]?siren|\bQ2B\b|federal ?Q\b|wind[ -]?up|\bthe Q\b|\bQ[ -]?horn|\bQ2\b|Q-?Sirene|\bA Q\b',re.I)
for k in ['N69','N145','N194','N254','P11','P38','P53','P74','P319','P363','P397','P580','P869','P913','P922','P967']:
    t=rows[k]['text']; y=m.search(t); a=max(0,y.start()-60); print(k, re.sub(r'\s+',' ',t[a:y.end()+40]))
