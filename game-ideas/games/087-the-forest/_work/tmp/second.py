# second search after the draft: hits per topic in reviews that the manual does not cite yet
import json,re,glob,sys
R=[json.loads(l) for l in open('/home/claude/gmwork/games/087-the-forest/_work/reviews/raw.jsonl')]
txt=' '.join(open(f).read() for f in glob.glob('/home/claude/gmwork/games/087-the-forest/[01]*.md'))
cited=set(re.findall(r'\b[NP]\d+\b',txt))
T={
'laboratory':r'laborator|\blabs?\b|лаборатор|实验室|研究所|實驗室|연구소|研究施設',
'boss':r'\bboss|босс|最终BOSS|보스|ボス',
'keycard':r'key ?card|ключ[- ]?карт|карт[а-я]* доступ|门禁|钥匙卡|房卡|keykart|kartın|cart[ãa]o|tarjeta|카드|カード',
'ending':r'\bendings?\b|концовк|结局|結局|\bson(u|unu|lar)\b.{0,15}(oyun|iki)|\bfina(l|is)\b.{0,12}(alternativ|dois|dos)|엔딩|エンディング',
'red man/paint':r'red (man|guy|paint)|красн\w+ (мужик|челов|краск)|红(人|漆|色颜料|颜料|涂)|kırmızı|hombre rojo|homem vermelho',
'effigy':r'effig|чучел|тотем|图腾|雕像|totem|효시',
'worm':r'\bworms?\b|червь|червя|香肠|蠕虫|虫子|solucan|벌레',
'snow':r'\bsnow|снежн|снег|雪山|雪地|karlı|neve\b|nieve|설산|雪',
'village':r'village|деревн|村|köy|aldeia|pueblo|마을',
'crocodile, shark, turtle':r'crocod|alligator|shark|turtle|крокодил|акул|черепах|鳄鱼|鲨鱼|乌龟|海龟|timsah|köpek ?bal|kaplumba|상어|거북|亀|サメ',
'armour':r'armou?r|брон[яюи]|盔甲|护甲|zırh|armadura|갑옷|防具',
'traps':r'\btraps?\b|ловушк|陷阱|tuzak|armadilha|trampa|함정|罠',
'guns':r'flintlock|pistol|flare gun|\bguns?\b|пистолет|ракетниц|мушкет|燧发枪|信号枪|手枪|tabanca|권총',
'houseboat/raft/zipline/glider':r'house ?boat|zip ?line|hang ?glid|\bраft|дельтаплан|плот\b|船屋|滑翔|滑索|木筏|sal\b.{0,10}yap',
'creative/peaceful/hard':r'creative|peaceful|hard ?(mode|survival)|творческ|мирн\w+ (режим|сложн)|创造模式|和平|困难|硬核|yaratıcı|barışçıl|pac[íi]fic|modo criativo',
'food':r'\bstew|berr(y|ies)|mushroom|soup|ягод|гриб|суп|蓝莓|蘑菇|炖|meyve|mantar|버섯|베리',
}
cap=int(sys.argv[1]); w=int(sys.argv[2]); want=sys.argv[3:]
for k,p in T.items():
    if want and not any(k.startswith(x) for x in want): continue
    rx=re.compile(p,re.I); h=[(r,rx.search(r['text'])) for r in R if rx.search(r['text'])]
    u=[(r,m) for r,m in h if r['n'] not in cited]
    u.sort(key=lambda x:-len(x[0]['text']))
    print(f'\n@@ {k}: {len(h)} reviews, {len(u)} not cited')
    for r,m in u[:cap]:
        t=r['text']; print('  ',r['n'],r['date'][:4],re.sub(r'\s+',' ',t[max(0,m.start()-w):m.end()+w]))
