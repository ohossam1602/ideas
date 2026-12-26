import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r'genunchi|albastr|gonat|γόνατ|blå ?kn|knän|الركب|ركبة|rodilla|joelho|genou|ginocch|колен|колін|kolan|무릎|膝|เข่า|\bknee|\bBK\b',re.I)
done={'P16','P32','P40','P49','P63','P65','P73','P90','P93','P155','P170','P171','P172','P177','P183','P188','P218','P220','P222','P224','P229','P234','P254','P260','P262','P270','P271','P277','P297','P301','P359','P370','P371','P375','P428','P438','P440','P443','P447','P458','P462','P516','P548','P560','P575','P584','P638','P642','P645','P668','P688','P696','P715','P716','P744','P758','P765','P791','P811','P819','P828','P845','P869','P903','P910','P914','P931','P950','P953','P955','P959','P967','P980'}
for r in R:
    n=r.get('n','')
    if not n.startswith('P') or n in done: continue
    t=r['text'].replace('\n',' ')
    m=rx.search(t)
    if m: print(n,r['language'][:3],'|',t[max(0,m.start()-80):m.end()+60])
