import json,re
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n')]
m=re.compile(r'\bsongs?\b|\btunes?\b|\bOST\b|\bjams?\b|\btrack\b|\bbeats\b|canzon|canción|chanson|песн|piosenk|şarkı|歌|노래|Lieder\b|melod',re.I)
base={'N50','N239','N331','N655','N937','N941','P1','P524','P664','P731','P773','P817','P831','P865','P975'}
for r in rows:
    if r['n'] in base: continue
    x=m.search(r['text'])
    if x:
        t=r['text']; a=max(0,x.start()-70); print(r['n'], re.sub(r'\s+',' ',t[a:x.end()+60]))
