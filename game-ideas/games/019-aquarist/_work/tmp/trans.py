import json,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
p=re.compile(r'translat|übersetz|tradu(ct|zi)|tłumacz|перевод|翻译|翻譯|汉化|翻訳|번역|çeviri',re.I)
for r in rows:
    t=r['text'] or ''
    m=p.search(t)
    if m: print(('P' if r['kind']=='positive' else 'N')+str(r['n']).lstrip('PN'),t[max(0,m.start()-60):m.end()+60].replace(chr(10),' '))
