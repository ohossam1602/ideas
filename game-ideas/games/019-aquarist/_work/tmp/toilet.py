import json,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
p=re.compile(r'toilet|flush|toilette|klo|inodoro|váter|privada|унитаз|马桶|馬桶|トイレ|변기|tuvalet|kibl',re.I)
for r in rows:
    t=r['text'] or ''
    m=p.search(t)
    if m: print(('P' if r['kind']=='positive' else 'N')+str(r['n']).lstrip('PN'),t[max(0,m.start()-70):m.end()+70].replace(chr(10),' '))
