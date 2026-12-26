import json,re
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n')]
m=re.compile(r'siren|sirene|sirena|sereia|syren|сирен|サイレン|사이렌|警笛|警报',re.I)
x=re.compile(r'\bQ\b|\bQ[ -]?siren|Q2B|federal|wind[ -]?up|mechanical|mécanique|mechanisch|механич',re.I)
hit=[r for r in rows if m.search(r['text']) and x.search(r['text'])]
print(len(hit),[r['n'] for r in hit])
for r in hit:
    if r['n'] not in {'N69','N194','N254','P11','P38','P53','P74','P319','P363','P397','P580','P869','P913','P922','P967'}:
        t=r['text']; y=x.search(t); a=max(0,y.start()-80); print(r['n'], re.sub(r'\s+',' ',t[a:y.end()+80]))
