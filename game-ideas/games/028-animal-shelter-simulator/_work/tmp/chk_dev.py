import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv=[json.loads(l) for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
pos=[d for d in rv if d['kind']=='positive' and re.fullmatch(r'P\d+',d['n'])]
pat=(r'\bdevs?\b|developer|creator|\bstudio\b|\bteam\b|разработчик|создател|开发|開發|制作组|製作|作者|開発|개발|제작|entwickler|macher|desarrollador|creadores|développeur|concepteurs|desenvolvedor|criadores|produtora|twórc|deweloper|producent|geliştirici|yapımcı|yapimci|sviluppator|ผู้พัฒนา|nhà phát triển'
     r'|donat|charit|寄付|捐|기부|spende|пожертв|благотвор|bağış')
r=re.compile(pat,re.I)
h=[d for d in pos if r.search(d['text'])]
print(len(h))
for d in h:
    t=d['text'];m=r.search(t)
    print(d['n'],d['language'][:3],'|',t[max(0,m.start()-70):m.end()+90].replace('\n',' '))
