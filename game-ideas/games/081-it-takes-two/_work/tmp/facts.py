import json,sys,re,glob
lo,hi=int(sys.argv[1]),int(sys.argv[2])
base='/home/user/gmwork/games/081-it-takes-two/_work/reviews/'
rows={}
for l in open(base+'raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
K=r"""chapter|level|boss|mini|squirrel|wasp|bee|vacuum|hoover|tool ?box|hammer|nail|spider|frog|mole|toad|beetle|baboon|monkey|elephant|cutie|space|castle|clock|cuckoo|snow|globe|skat|sled|ski|garden|green|pond|attic|music|sing|voice|cymbal|dungeon|diablo|mage|wizard|knight|train|dino|pirat|octop|circus|toy|kaleid|dragon|chess|tank|race|snail|tug|achiev|secret|easter|hidden|refer|control|keyboard|mouse|camera|aim|split|screen|save|checkpoint|respawn|die|death|dying|language|subtit|dub|deck|linux|proton|crash|bug|lag|fps|hour|price|sale|friend.?s pass|remote|cross|update|patch|launcher|epilep|sick|difficult|easy|hakim|book|rose|letter|ending|kiss|bus|mother|father|wife|engineer|doll|clay|wood|sap|match|honey|magnet|gravity|size|shrink|grow|clone|time|wheel|swing|photo|camera|paint|draw|piano|plane|underpant|zip|rail|slide|surf|jump|dash|swim|fish|weapon|gun|shoot|abilit|skill|power|mechanic|parod|zelda|mario|portal|star wars|street|kombat|tekken|guitar|
глав|уров|босс|мини|бел[кo]|ос[аыу]|пылесос|молот|гвозд|паук|лягуш|крот|жук|обезьян|слон|лапк|космос|замок|час[ыо]в|кукуш|снеж|шар|сад|пруд|чердак|музык|поёт|голос|поезд|дино|пират|осьминог|цирк|игруш|драк|шахм|танк|гонк|улит|достиж|секрет|пасхал|скрыт|отсыл|управл|клав|мыш|камер|экран|сохран|чекп|язык|озвуч|субтит|дек|вылет|баг|цен|скид|пропуск|обновл|лаунч|сложн|легк|хаким|книг|роуз|письм|конц|финал|магнит|врем|клон|способн|механик|меха|прыж|рыб|рисов|фото|
章|关|boss|小游戏|松鼠|黄蜂|蜜蜂|蜂|吸尘器|工具箱|锤|钉|蜘蛛|青蛙|鼹鼠|甲虫|猴|狒狒|象|太空|宇宙|城堡|钟|布谷|雪|水晶球|花园|池塘|阁楼|音乐|歌|声|火车|恐龙|海盗|章鱼|马戏|玩具|万花筒|龙|棋|坦克|赛|蜗牛|拔河|成就|彩蛋|隐藏|致敬|手柄|键盘|鼠标|视角|瞄准|分屏|存档|检查点|复活|死亡|语言|字幕|配音|中文|闪退|bug|掉线|帧|小时|价|折|通行证|远程|更新|难度|哈金|书|罗斯|露丝|信|结局|亲|工程师|泥|木|蜂蜜|磁|重力|变大|变小|分身|时间|画|拍照|钢琴|飞机|内裤|滑|跳|冲刺|鱼|武器|枪|技能|能力|魔法|战士|法师|
章|レベル|ボス|ミニ|リス|蜂|掃除機|ハンマー|釘|クモ|カエル|モグラ|象|ゾウ|宇宙|城|時計|雪|庭|屋根裏|音楽|実績|隠|操作|キーボード|画面|セーブ|チェック|言語|字幕|吹|バグ|時間|円|フレンドパス|難|本|手紙|
챕터|보스|미니|다람쥐|벌|청소기|망치|못|거미|개구리|두더지|코끼리|큐티|우주|성|시계|눈|정원|다락|음악|업적|숨|조작|키보드|화면|저장|언어|자막|버그|시간|원|친구패스|난이|책|편지|
cap[ií]tul|fase|chef|esquil|vespa|abeja|avispa|aspirad|martel|martillo|clavo|prego|aranh|araña|sapo|rana|topo|elefant|espa[cç]|castel|castill|relo[jg]|nieve|neve|jard|m[uú]sic|logro|conquist|secret|oculto|controle|control|teclado|pantalla|tela|guard|salv|idioma|dublad|doblaj|legend|bug|hora|pre[cç]|libro|livro|carta|final|dificul|
kapitel|eichh|wespe|staub|hammer|nagel|spinne|frosch|maulwurf|elefant|weltraum|schloss|uhr|schnee|garten|musik|errungen|geheim|steuerung|tastatur|bildschirm|speicher|sprache|fehler|stunde|preis|buch|brief|ende|schwer|
b[oö]l[uü]m|sincap|ar[ıi]|s[uü]p[uü]rge|çekiç|çivi|örümcek|kurba|fil|uzay|kale|saat|kar|bahçe|müzik|başar|gizli|kontrol|klavye|ekran|kay[ıi]t|dil|altyaz|türkçe|fiyat|kitap|mektup|son|zor|
chapitre|écureuil|guêpe|aspirat|marteau|clou|araign|grenouille|taupe|éléphant|espace|château|horloge|neige|jardin|musique|succès|caché|contr[oô]le|clavier|écran|sauvegard|langue|heure|prix|livre|lettre|fin|diffic"""
R=re.compile('|'.join(x for x in re.sub(r'\n','',K).split('|') if x),re.I)
for n in range(lo,hi+1):
    r=rows.get('P%d'%n)
    if not r: continue
    t=re.sub(r'\s+',' ',r['text']).strip()
    if len(t)<=330: continue
    t=t[290:]
    parts=re.split(r'(?<=[.!?。！？…；])\s*| / ',t)
    out=[p for p in parts if p and R.search(p) and len(re.findall(R,p))>=2]
    s=' ‖ '.join(out)[:int(sys.argv[3])]
    if s: print('[P%d %s %s] %s\n'%(n,r['language'],r['date'][:7],s))
