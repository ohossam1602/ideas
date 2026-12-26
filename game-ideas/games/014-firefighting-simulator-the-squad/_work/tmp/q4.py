import json,re
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n')]
m=re.compile(r'(?<![\w])[Qq](?![\w\'])|\bQs\b|\bQ[- ]?sirens\b|Federal signal|\bqsiren|air ?horn',re.I)
base={'N69','N145','N194','N254','P11','P38','P53','P74','P319','P363','P397','P580','P869','P913','P922','P967'}
for r in rows:
    if r['n'] in base: continue
    y=m.search(r['text'])
    if y:
        t=r['text']; a=max(0,y.start()-60); print(r['n'], re.sub(r'\s+',' ',t[a:y.end()+60]))
