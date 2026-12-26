import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv=[json.loads(l) for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
pos=[d for d in rv if d['kind']=='positive' and re.fullmatch(r'P\d+',d['n'])]
pat=r'donat|charit|real(-life)? (animal )?shelter|shelters in real|actual shelter|寄付|捐|기부|후원|spende|spendet|пожертв|благотвор|przekaz|dotac|charyta|schroniska.{0,40}(pienią|zysk)|doa(ç|c)[aã]o|doaram|donaci|don(n)?ent|reversé|associations?|bağış|beneficenza|donazion|บริจาค|quyên góp'
r=re.compile(pat,re.I)
h=[d for d in pos if r.search(d['text'])]
print(len(h),[d['n'] for d in h])
for d in h:
    t=d['text']; m=r.search(t)
    print(d['n'],d['language'][:3],'..',t[max(0,m.start()-100):m.end()+100].replace('\n',' '))
