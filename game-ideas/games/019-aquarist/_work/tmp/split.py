import json,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in rows if r['kind']=='negative']
pos=[r for r in rows if r['kind']=='positive' and len((r['text'] or ''))>=3]
pl=r'plac(e|ing|ement)|rotat|platzier|dreh|placer|coloc|摆放|擺放|配置|yerleştir|döndür'
ct=r'control|clunky|steuerung|commande|maniab|sterowan|управлен|操作|조작|kontrol'
build=r'decorat|design|arrang|build|customi[sz]|set ?up|creat|dekor|gestalt|einricht|décor|aménag|decora|diseñ|布置|装饰|裝飾|造景|レイアウト|飾|꾸미|장식|dekorasyon|tasarla|süsle|декор|оформл|обустр|urządza|dekorac'
P,C,B=[re.compile(x,re.I) for x in (pl,ct,build)]
for name,rs in (('bad',neg),('good',pos)):
    t=lambda r:r['text'] or ''
    both=[r for r in rs if P.search(t(r)) or C.search(t(r))]
    print(name,'union',len(both),'| with placing/turning word',sum(1 for r in both if P.search(t(r))),'| only control word',sum(1 for r in both if not P.search(t(r))),'| with building/decorating word (all reviews)',sum(1 for r in rs if B.search(t(r))))
    if name=='bad':
        only=[r for r in both if not P.search(t(r))]
        for r in only[:8]:
            m=C.search(t(r)); print('   N'+str(r['n']).lstrip('PN'),t(r)[max(0,m.start()-80):m.end()+80].replace(chr(10),' '))
