import json,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in rows if r['kind']=='negative']
main=re.compile(r'plac(e|ing|ement)|rotat|control|clunky|steuerung|platzier|dreh|commande|placer|maniab|coloc|sterowan|управлен|操作|摆放|擺放|配置|조작|yerleştir|kontrol|döndür',re.I)
placing=re.compile(r'plac(e|ing|ement)|rotat|platzier|dreh|placer|coloc|摆放|擺放|配置|yerleştir|döndür|turn|mov(e|ing) (the |an )?(object|item|rock|decor)|object|decor|bewegen|размещ|расстав|поворач|배치|회전|回転|放置',re.I)
n=0
for r in neg:
    t=r['text'] or ''
    if main.search(t) and not placing.search(t):
        n+=1
        m=main.search(t)
        print('N'+str(r['n']).lstrip('N'),'|',t[max(0,m.start()-50):m.end()+45].replace(chr(10),' '))
print(n)
