import json,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
d={(('P' if r['kind']=='positive' else 'N')+str(r['n']).lstrip('PN')):r for r in rows}
p=re.compile(r'plac(e|ing|ement)|commande|control',re.I)
for k in ['P7','P76','P118','P200','P364','P703','P718','P787','N2','N64','N68','N136']:
    t=d[k]['text']; m=p.search(t)
    print(k,'|',t[max(0,m.start()-70):m.end()+50].replace(chr(10),' '))
