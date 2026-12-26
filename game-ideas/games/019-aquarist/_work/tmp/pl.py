import json,re,random
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
pos=[r for r in rows if r['kind']=='positive' and re.search(r'\w\w',r['text'] or '')]
regex=r'plac(e|ing|ement)|rotat|control|clunky|steuerung|platzier|dreh|commande|placer|maniab|coloc|sterowan|управлен|操作|摆放|擺放|配置|조작|yerleştir|kontrol|döndür'
p=re.compile(regex,re.I)
hit=[r for r in pos if p.search(r['text'])]
print(len(hit))
random.seed(7)
for r in random.sample(hit,18):
    t=r['text']; m=p.search(t)
    print('P'+str(r['n']).lstrip('P'),'|',t[max(0,m.start()-90):m.end()+90].replace(chr(10),' '))
