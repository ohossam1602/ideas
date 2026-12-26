import json,re
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rows={r['n']:r for r in rows if r.get('n')}
m=re.compile(r'music|soundtrack|musik|musique|música|musica|muzyk|muzik|müzik|музык|音乐|音樂|BGM|音楽|음악|hudb',re.I)
for k in ['N50','N239','N331','N655','N937','N941','P1','P524','P664','P731','P773','P817','P831','P865','P975']:
    t=rows[k]['text']
    x=m.search(t)
    a=max(0,x.start()-60); print(k, re.sub(r'\s+',' ',t[a:x.end()+80]))
