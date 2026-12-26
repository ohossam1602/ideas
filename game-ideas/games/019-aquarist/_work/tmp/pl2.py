import json,re,collections
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
pos=[r for r in rows if r['kind']=='positive' and re.search(r'\w\w',r['text'] or '')]
neg=[r for r in rows if r['kind']=='negative']
regex=r'plac(e|ing|ement)|rotat|control|clunky|steuerung|platzier|dreh|commande|placer|maniab|coloc|sterowan|управлен|操作|摆放|擺放|配置|조작|yerleştir|kontrol|döndür'
p=re.compile(regex,re.I)
for nm,s in (('good',pos),('bad',neg)):
    c=collections.Counter(); only=collections.Counter(); ids=collections.defaultdict(list)
    for r in s:
        t=r['text'] or ''
        ws=[]
        for m in p.finditer(t):
            a=m.start()
            while a>0 and (t[a-1].isalpha() and t[a-1].isascii()): a-=1
            b=m.end()
            while b<len(t) and t[b].isalpha() and t[b].isascii(): b+=1
            ws.append(t[a:b].lower())
        if not ws: continue
        for w in set(ws): c[w]+=1
        key=tuple(sorted(set(ws)))
        junk=[w for w in key if w.startswith('recommand') or w in('place','places','fireplace','workplace','replace','replaced','replacing','recommandé','recommandée')]
        if len(junk)==len(key):
            ids[nm].append(('P' if r['kind']=='positive' else 'N')+str(r['n']).lstrip('PN'))
    print(nm,len(ids[nm]),'hits only from place/replace/recommande-type words:',ids[nm])
    print('  top words',c.most_common(16))
