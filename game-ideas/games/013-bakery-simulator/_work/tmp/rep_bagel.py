import json,re,io,sys
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/013-bakery-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
R=[d for d in R if d.get('n')]
rx=re.compile(r'bagel|bagle|pretzel|bretzel|brezel|brezn|pretzl|preztel|precel|bajgiel|prec[íe]l|preclík|perec|'
 r'бейгл|бэйгл|бублик|крендел|брецел|претцел|брєцел|'
 r'贝果|貝果|百吉|椒盐卷|扭结|扭結|德国结|德國結|碱水包|鹼水包|蝴蝶脆|普雷结|纽结|紐結|'
 r'ベーグル|プレッツェル|프레첼|프렛첼|베이글|เพรทเซล|เบเกิล|simit',re.I)
for d in R:
    t=' '.join(d['text'].split())
    ms=list(rx.finditer(t))
    if not ms: continue
    spans=[]
    for m in ms:
        s=max(0,m.start()-int(sys.argv[2])); e=min(len(t),m.end()+int(sys.argv[2]))
        if spans and s<=spans[-1][1]: spans[-1][1]=e
        else: spans.append([s,e])
    kind=d['n'][0]
    if kind!=sys.argv[1]: continue
    print(d['n'], '(%d):'%len(t), ' || '.join(t[s:e] for s,e in spans)[:int(sys.argv[3])])
