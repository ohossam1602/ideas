import json,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in rows if r['kind']=='negative']
main=re.compile(r'plac(e|ing|ement)|rotat|control|clunky|steuerung|platzier|dreh|commande|placer|maniab|coloc|sterowan|управлен|操作|摆放|擺放|配置|조작|yerleştir|kontrol|döndür',re.I)
obj=re.compile(r'plac(e|ing|ement)|rotat|position|turn|object|decor|item|stone|rock|plant|platz|dreh|stein|objekt|deko|placer|objet|pierre|décor|coloc|girar|decora|yerleştir|döndür|旋转|旋轉|摆|擺|位置|装饰|裝飾|石|配置|置|회전|배치|돌|поворач|повер|камн|предмет|декор|размещ|расстав|вращ',re.I)
for r in neg:
    t=(r['text'] or '').replace(chr(10),' ')
    if not main.search(t): continue
    ms=[m for m in main.finditer(t)]
    out=[t[max(0,ms[0].start()-55):ms[0].end()+55]]
    o=[m for m in obj.finditer(t) if abs(m.start()-ms[0].start())>55]
    if o: out.append(t[max(0,o[0].start()-40):o[0].end()+40])
    print('N'+str(r['n']).lstrip('N'),'|',' // '.join(out))
