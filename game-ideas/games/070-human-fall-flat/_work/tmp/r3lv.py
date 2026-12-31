import json,re,sys
L={
'Miniature':r'miniatur|миниатюр|迷你|微缩|微縮|缩小|小人国|ミニチュア|미니어처|minyat|miniatura',
'Underwater':r'underwater|под ?вод|水下|海底|海中|해저|언더워터|submarin|sous l.eau|unterwasser|subaqu|su alt',
'Copper':r'copper|медн|黄铜|铜世界|銅|구리|kupfer|cobre|cuivre',
'Ice':r'\bice\b|冰|лёд|лед\b|ледян|얼음|\beis\b|hielo|gelo|glace|snow|снег|雪',
'City':r'\bcity\b|город|城市|都市|stadt|ciudad|cidade',
'Forest':r'forest|лес\b|森林|フォレスト|\bwald|bosque|floresta|포레스트',
'Lab':r'\blab\b|laborator|лаборатор|实验室|實驗室|ラボ|실험실',
'Lumber':r'lumber|лесопил|伐木|木材|럼버',
'Hike':r'\bhike|hiking|поход|徒步|远足|登山|하이크|wander',
'Candy':r'candy|конфет|сладк|糖果|キャンディ|캔디|süßig|dulce|doce',
'Steampunk':r'steampunk|стимпанк|蒸汽|스팀펑크',
'Viking':r'viking|викинг|维京|維京|바이킹',
'Jail':r'jail|prison|тюрьм|监狱|越狱|감옥|gefäng|roblox',
'Dockyard':r'dockyard|верф|船坞|船厂|덕야드|werft',
'Demolition':r'demoli|снос|拆除|拆迁|建筑工地|工地|철거|abriss|construction',
'Carry':r'\bcarry\b|搬运|переноск|나르기',
'Train':r'\btrain\b|поезд|火车|列车|기차|\bzug\b|tren\b|trem\b',
'Mountain':r'mountain|\bгор[аыу]\b|山峰|山脉|高山|berg\b|monta',
'Mansion':r'mansion|особняк|大厦|公馆|豪宅|宅邸|第一关',
'Power':r'power plant|power station|electric|электростанц|发电厂|發電廠|电厂|kraftwerk|발전소|truck|грузовик|卡车|coal|煤|central el|usina',
'Aztec':r'aztec|ацтек|azteca|阿兹特克|阿茲|azteke|aztek|마야|maya|아즈텍|アステカ|aztèque',
'Dark':r'\bdark\b|тьма|темн[ыо]|黑暗|暗黑|다크|dunkel|escur|oscur|ダーク|bell',
'Castle':r'castle|замок|замк|城堡|\bburg|schloss|castillo|castelo|château|성\b|kale\b|catapult|катапульт|投石',
'RedRock':r'red ?rock|красн|红岩|紅岩|레드|canyon|仙人掌',
'Tower':r'\btower|башн|高塔|塔|타워|\bturm|torre',
'Museum':r'museu|музей|музе|博物|박물관|ミュージアム',
'Port':r'\bport\b|порт\b|港|포트|hafen|puerto|porto\b',
'TestCh':r'test chamber|后室|後室|backroom|тестов|камер[аы] исп|테스트|テスト',
'Water':r'water level|boat|лодк|水关|水那|船|\bboot\b|barco|bateau|weiqi|bote\b|보트|물 |ボート|水域|raft',
'Golf':r'golf|гольф|高尔夫|골프',
'Factory':r'\bfactory|завод|фабрик|工厂|工廠|공장|fabrik|fábrica',
'Thermal':r'thermal|термал|温泉|热力|火山|volcan|вулкан',
'Steam':r'steam level|steam map|pipes|管道|水管|труб',
}
w=sys.argv[1].split(',')
kind=sys.argv[2]
for l in open('../reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l)
    if not r['n']: continue
    if kind!='B' and r['n'][0]!=kind: continue
    t=r['text'].replace('\n',' ')
    for k in w:
        ms=[m for m in re.finditer(L[k],t,re.I)]
        if ms:
            m=ms[0]
            print(k,r['n'],r['date'],len(ms),'|',t[max(0,m.start()-70):m.end()+90])
