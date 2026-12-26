import json,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
d={(('P' if r['kind']=='positive' else 'N')+str(r['n']).lstrip('PN')):r for r in rows}
ids=['P2','P7','P40','P76','P118','P121','P147','P200','P246','P252','P269','P321','P364','P431','P483','P513','P518','P552','P560','P573','P587','P599','P654','P703','P713','P718','P773','P787','P796','P837','N2','N64','N68','N81','N135','N136','N165']
p=re.compile(r'plac(e|ing|ement)|commande|recommand',re.I)
for k in ids:
    t=d[k]['text']; ms=list(p.finditer(t))
    m=ms[0]
    print(k,'|',t[max(0,m.start()-45):m.end()+35].replace(chr(10),' '))
