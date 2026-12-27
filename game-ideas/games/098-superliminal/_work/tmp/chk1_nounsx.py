import re,json,glob
base='/home/user/gmwork/games/098-superliminal/'
R=[json.loads(l) for l in open(base+'_work/reviews/raw.jsonl',encoding='utf8')]
R=[d for d in R if d.get('n')]
man=' '.join(open(f,encoding='utf8').read() for f in glob.glob(base+'[01]*.md'))
cited=set(re.findall(r'\b[NP]\d{1,4}\b',man))
nouns=r'棋|奶酪|芝士|苹果|風扇|风扇|闹钟|鬧鐘|电梯|電梯|房子|城堡|泳池|楼梯|月亮|星空|星座|影子|阴影|油漆|厨房|小刀|血|走廊|冰箱|售货机|贩卖机|可乐|汽水|灭火器|狗|海报|标牌|鸭|香蕉|画|雪|雨|停车场|пешк|шахмат|сыр|яблок|вентил|будильник|лифт|замок|бассейн|лестниц|луна|луну|звезд|краск|нож|кров|коридор|автомат|газиров|огнетуш|собак|плакат|тень|теней|チェス|チーズ|りんご|リンゴ|扇風機|時計|エレベーター|階段|月|星|影|ペンキ|血|廊下|自販機|消火器|犬|피|사과|체스|치즈|엘리베이터|시계|달|별|그림자|peón|ajedrez|queso|manzana|ascensor|alarma|luna|estrella|sombra|pintura|sangre|perro|gato|xadrez|queijo|maçã|elevador|relógio|sangue|cachorro|échec|fromage|pomme|ascenseur|réveil|étoile|ombre|peinture|chien|Schach|Käse|Apfel|Aufzug|Wecker|Mond|Sterne|Schatten|satranç|piyon|peynir|elma|asansör|merdiven|kan\b'
r=re.compile(nouns,re.I); out=[]
for d in R:
    if d['n'] in cited or d['language']=='english': continue
    hs=set(m.group(0).lower() for m in r.finditer(d['text']))
    if len(hs)>=3: out.append((len(hs),d['n'],d['language'],sorted(hs)))
out.sort(reverse=True); print(len(out))
for o in out[:50]: print(*o)
