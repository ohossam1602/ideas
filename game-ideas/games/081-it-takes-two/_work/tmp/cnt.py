import json,re
pats={
'elephant':r'elephant|elefant|éléphant|слон|大象|小象|cutie|フキ|キューティ|象|코끼리|\bfil\b|\bfili|słoni',
'book/Hakim':r'hakim|хаким|哈金|ハキム|하킴|\bbook\b|книг|那本|破书|libro|livro|buch|kitap|livre',
'friend pass':r"friend'?s? ?'?pass|friend pass|好友通行证|好友通行證|フレンドパス|朋友通行证|pase de amigo|passe de amigo|Freundespass",
'music/sound':r'music|soundtrack|музык|саундтрек|音乐|音樂|配乐|música|musique|musik|müzik|音楽|음악',
'pixar/disney':r'pixar|disney|пиксар|皮克斯|迪士尼|迪斯尼',
'camera':r'\bcamera|камер|视角|視角|cámara|câmera|kamera|カメラ|카메라',
'laughter':r'laugh|funny|humou?r|смешн|юмор|хохот|搞笑|笑|risas|risada|lustig|rire|gülme|komik',
'arguing':r'argu|yell|scream|fight with|ссор|руга|крича|吵架|discutir|pelea|brig|kavga',
'divorce joke':r'divorc|развод|离婚|離婚|разве[дс]|boşan|이혼|Scheidung',
'split screen':r'split.?screen|分屏|раздел[её]нн|pantalla dividida|tela dividida|geteilt|画面分割',
'too long':r'too long|overstay|drag|затян|太长|冗长|拖沓|demasiado largo|zu lang|trop long',
'kaleidoscope/epilep/nausea':r'kaleido|万花筒|калейдоскоп|epilep|эпилеп|癫痫|motion sick|naus|укачив|晕|migrain',
'spider/insect':r'spider|паук|蜘蛛|arachn|insect|насеком|虫|araña|aranha|örümcek|虫',
'too easy':r'too easy|no challenge|mind.?numb|слишком легк|太简单|没有挑战|braindead|very easy',
'hard for beginners':r'手残|beginner|newbie|not a gamer|non.?gamer|нович|新手|不会玩|never played|casual',
'ultra looks':r'beautiful|graphic|visual|画面|красив|график|美术|gráfic|hermos|lind[oa]|Grafik',
'minigame':r'mini.?gam|мини.?игр|小游戏|小遊戲|minijueg|minijog|ミニゲーム|미니게임|minispiel|mini.?jeu|mini.?oyun',
'story':r'story|сюжет|истори|剧情|劇情|故事|historia|história|histoire|Geschichte|hikaye|스토리|ストーリー'}
rows=[r for r in (json.loads(l) for l in open('/home/user/gmwork/games/081-it-takes-two/_work/reviews/raw.jsonl',encoding='utf-8')) if r.get('n')]
for k,p in pats.items():
    r=re.compile(p,re.I); n=sum(1 for x in rows if x['n'][0]=='N' and r.search(x['text'])); q=sum(1 for x in rows if x['n'][0]=='P' and r.search(x['text']))
    print(f'{k:30} N {n:4} P {q:4}')
print(len([x for x in rows if x['n'][0]=='N']),len([x for x in rows if x['n'][0]=='P']))
