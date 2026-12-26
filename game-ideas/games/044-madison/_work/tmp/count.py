import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
P=[r for r in R if r.get('n') and r['n'][0]=='P']; N=[r for r in R if r.get('n') and r['n'][0]=='N']
def cnt(name,rx,ex=None):
    c=re.compile(rx,re.I)
    p=[r['n'] for r in P if c.search(r['text'])]; n=[r['n'] for r in N if c.search(r['text'])]
    print(f"{name}: P {len(p)} of 992 = {100*len(p)/992:.1f} %   N {len(n)} of 441 = {100*len(n)/441:.1f} %")
    return p,n
eng=r'\bcamera\b|\bcameras\b|polaroid|\bphoto|\bpicture'
print('ENGLISH WORDS ONLY'); cnt('camera/cameras/polaroid/photo/picture',eng); cnt('camera only',r'\bcameras?\b'); cnt('polaroid|photo only',r'polaroid|photo')
allw=eng+r'|c[âá]mara?|c[âa]mera|foto|камер|фот[оа]|полароид|снимк|相机|相機|拍立得|照片|拍照|照相|카메라|사진|폴라로이드|appareil|kamer|aparat|zdj[eę]c|fotoğraf|カメラ|写真|macchina fotografica'
p,n=cnt('camera/photo words in all languages',allw)
# leave out camera movement words
move=re.compile(r'camera (shak|sway|bob|mov|motion|angle)|shak\w+ (cam|camera)|head ?bob',re.I)
p2=[x for x in P if re.search(allw,x['text'],re.I) and not move.search(x['text'])]
print('without reviews that also name camera shake',len(p2))
bk=r'blue ?-?knee|\bblue nees|син(ие|их|им|ими|е) колен|синеколен|синие коленки|голубые колен|blaue? ?n? ?knie|rodillas? azul|joelhos? azu|mavi ?diz|niebieski\w* kolan|sine kol|青膝|蓝膝|藍膝|蓝色膝盖|블루 ?니|파란 ?무릎|genoux bleu|ginocchia blu|сині колін|bluekne|blue kness|blu knees|blueknees|blue kn'
bp,bn=cnt('Blue Knees by name',bk)
cnt('Visage',r'visage|面容|визаж|비사지|ヴィサージュ')
cnt('P.T.',r'\bp\.? ?t\.?\b|silent hills|playable teaser')
cnt('Visage or P.T.',r'visage|面容|визаж|\bp\.? ?t\.?(?=[\s,.)!?]|$)|silent hills')
cnt('random/randomised',r'random|aleator|случайн|рандом|随机|隨機|랜덤|zufäll|losow|rastgele')
cnt('maze/labyrinth',r'\bmaze|labyrinth|laberinto|labirinto|лабиринт|迷宫|迷宮|미로|labirynt|labirent')
cnt('clock',r'\bclock|часы|часами|часов[аоу]|reloj|rel[oó]gio|uhr(en)?\b|钟|鐘|時計|시계|zegar|saat(ler)?\b.*(bulmaca|duvar)|horloge')
cnt('friend/stream',r'\bfriend|stream|twitch|discord|amig[oa]s?\b|друз|стрим|朋友|直播|친구|arkadaş|freund|znajom|przyjaci|\bamis?\b')
cnt('Argentina/Latin',r'argentin|latin ?am|latinoam|аргентин|阿根廷|아르헨')
cnt('two people / small team',r'two (people|person|man|devs|developers|guys)|2 (people|person|devs|developers|personas|pessoas)|dos personas|duas pessoas|small team|два (человек|разраб)|двумя|двое|两个人|兩個人|два чел|zwei (leute|mann|personen)|iki kişi')
cnt('jump scare',r'jump ?-?scar|jumpscar|скрим|jumps?care|突脸|跳脸|跳殺|\bjs\b|점프 ?스케어|susto|sobressalt|schreckm')
cnt('drawer/door',r'drawer|\bdoors?\b.*(open|mouse)|дверь|двери|门|門|문 ?열|cajon|puertas')
cnt('suicide/trigger warning',r'suicid|trigger warning|самоуб|自杀|自殺|자살|selbstmord|intihar|samob[oó]j')
print(bp)
