import json,re
R=[json.loads(l) for l in open('D:/Omar Games/games/013-bakery-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r'bagel|pretzel|pretsel|prtzel|brezel|bretzel|brezn|simit|贝果|貝果|椒盐|椒鹽|扭结|扭結|卷饼|碱水|鹼水|百吉|ベーグル|プレッツェル|베이글|프레첼|бублик|крендел|бейгл|бэйгл|претцел|брецел|прецел|precel|bajgl|obwarzan',re.I)
G=[d for d in R if str(d['n']).startswith('P') and rx.search(d['text'])]
print(len(G))
for d in G:
    t=' '.join(d['text'].split()); ms=list(rx.finditer(t))
    s=max(0,ms[0].start()-130); e=min(len(t),ms[0].end()+170)
    print(d['n'],'::',t[s:e])
