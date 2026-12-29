import re,glob
txt='\n'.join(open(f).read() for f in sorted(glob.glob('full/*.txt')))
parts=[p for p in re.split(r'(?m)^(?=\[[NP]\d+ \d{4}-)',txt) if p.strip()]
D={}
for p in parts:
    q=p.replace('\n','');g=re.match(r'\[(([NP])\d+) (\S+) (\S+) (\S+)\] ?(.*)',q,re.S)
    D[g.group(1)]=(g.group(2),g.group(3),g.group(5),g.group(6))
L={
'parkour':r'park[ou]+r|паркур|跑酷|パルクール|파쿠르|free.?runn|parcour',
'night / Volatiles':r'\bnight|\bnoche|\bnoite|ноч|夜晚|夜魔|晚上|黑夜|夜の|夜は|夜に|夜間|\bgece|\bnoc[yąa]?\b|\bnuit|\bnacht|밤|volatile|volátil|прыгун',
'co-op / friends':r'co.?op\b|cooperat|кооп|friends|друзь|друг[аоу]?м|联机|朋友|好友|协力|協力|マルチ|amig[oa]s|arkadaş|znajomy|친구',
'story':r'\bstor(y|ies)|сюжет|剧情|故事|ストーリー|histór|histori|hikaye|fabuł|스토리|storyline|劇情',
'side quests':r'side.?quest|side.?mission|sidequest|побоч|支线|サブクエ|サイドクエ|secund[aá]ri|yan görev|支線',
'grappling hook':r'grappl|hook\b|крюк|кошк|钩爪|抓钩|勾爪|フック|gancho|kanca|\bhak\b',
'QTE':r'\bqte|quick.?time',
'weapon breaking / repair':r'durab|repair|weapon.{0,25}(break|broke)|break.{0,20}weapon|прочност|почин|ломает|耐久|修理|维修|durabil|repar',
'atmosphere / fear':r'atmos|scar(y|ed|ier)|terrif|creepy|атмосфер|страшн|氛围|恐怖|怖|miedo|medo|korku|ambienta|klimat',
'music / sound':r'music|soundtrack|\bost\b|музык|саундтрек|音乐|音樂|bgm|音楽|música|müzik|muzyk|sound|звук|音效',
'graphics':r'graphic|visual|графи|画质|画面|グラフィ|gráfic|grafik',
'optimisation, fps':r'\bfps\b|frame.?rate|optimi[sz]|оптимиз|优化|帧|lag\b|лаг|stutter|最適化|otimiz|fps',
'crash':r'crash|вылет|闪退|崩溃|クラッシュ|çök|kras?z',
'motion sickness':r'motion.?sick|nause|晕|укачив|тошн|3D酔|酔|mareo|enjoo|mide bulan|멀미|暈',
'better than Dying Light 2':r'better than (the )?(second|sequel|2|dl2|dying light 2|part 2)|than dying light 2|than dl2|лучше (второй|2)|比(2|二代|第二部)',
'cheater / hacker':r'cheat|hack(er|ed)|читер|外挂|开挂|作弊|チート|\bhile',
'repetitive / fetch':r'repetit|fetch|однообраз|однотип|принеси|重复|跑腿|おつかい|お使い|tekrar eden|monoton|boring|скучн|无聊',
'buggy (The Following)':r'\bbuggy|\bbuggies|багги|\bcar\b|машин|开车|载具|车子',
'Dead Island':r'dead island|死亡岛|デッドアイランド|\bDI\b',
"Mirror's Edge":r"mirror.?s.{0,2}edge|镜之边缘|ミラーズ",
'Far Cry':r'far ?cry|孤岛惊魂|ファークライ',
'Left 4 Dead':r'left ?4 ?dead|l4d|求生之路',
"Assassin's Creed":r"assassin|刺客信条|アサシン",
'Skyrim / Witcher / Fallout':r'skyrim|witcher|fallout|ведьмак|巫师',
'Dying Light: The Beast':r'the beast|困兽',
'Resident Evil':r'resident evil|biohazard|バイオハザ|生化危机',
'Borderlands':r'borderlands|无主之地|ボーダーランズ',
'Days Gone':r'days gone|往日不再',
'Dead Rising':r'dead rising|丧尸围城|デッドライジング',
'price / sale':r'\bsale\b|discount|\bprice|скидк|打折|セール|promo|indirim|wyprzeda|oferta|折扣',
'ads / launcher':r'\bads?\b|advert|реклам|广告|広告|trailer|reklam|propagand',
'lock-picking':r'lock.?pick|взлом|отмыч|开锁|撬锁|ピッキング|ロックピック',
'gore / dismember':r'gore|gory|dismember|расчлен|кров|血腥|断肢|ゴア|欠損|sangre|sangue',
'Hellraid':r'hellraid|地狱突袭|хеллрейд',
'Bozak':r'bozak|бозак|波札克|博扎克|巴札克',
'The Following':r'the following|信徒|последовател',
}
if __name__=='__main__':
    import sys
    print('| Subject | Search words (case ignored) | Of 1,000 negative | Of 1,090 positive |')
    for k,v in L.items():
        r=re.compile(v,re.I)
        n=sum(1 for i,(a,*_ ,t) in D.items() if a=='N' and r.search(t)); p=sum(1 for i,(a,*_,t) in D.items() if a=='P' and r.search(t))
        print(f'{k}: N {n} P {p}')
    print(sum(a[0]=='N' for a in D.values()),sum(a[0]=='P' for a in D.values()))
