import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
base='D:/Omar Games/games/020-electrician-simulator/_work/'
rows=[json.loads(l) for l in open(base+'reviews/raw.jsonl',encoding='utf-8')]
kw={
'drone':r'drone|дрон|квадрокоптер|无人机|無人機|ドローン',
'robot':r'\brobot|робот|机器人|機器人|ロボット',
'cassette':r'cassette|kasset|кассет|磁带|随身听|walkman|カセット|K7',
'headphones':r'headphone|headset|earphone|науш|耳机|耳機|ヘッドホン|ヘッドフォン|kopfh|kulakl|casque|auricular|słuchaw|fones? de ouvido',
'mouse':r'\bmouse\b|мыш|鼠标|滑鼠|マウス|\bMaus\b|souris|mysz|rat[oó]n',
'dryer':r'dryer|\bфен|吹风|ドライヤー|föhn|fön|haartrockner|saç kur|sèche|suszark|secador',
'toaster':r'toaster|тостер|烤面包|面包机|トースター|tost|grille-pain|tostad|torrad',
'mixer':r'\bmixer|миксер|打蛋|Handmixer|batteur|batidora|batedeira|çırpıcı',
'vacuum':r'vacuum|пылесос|扫地|吸尘|staubsaug|aspirat|süpürge|odkurz',
'gamepad':r'gamepad|game pad|controller|джойстик|геймпад|контроллер|手柄|コントローラ|\bpad\b',
'sensor':r'carbon|smoke (alarm|detector)|угарн|датчик|烟雾|一氧化碳|報警|报警器|警報|rauchmelder|co2|detector de',
'fan':r'\bfan\b|вентилятор|风扇|電風扇|扇風機|ventilator|ventilad|wentylator',
'soundcard':r'sound ?card|audio card|звуков\w+ карт|声卡|音效卡|サウンドカード|soundkarte|karta dźwięk|ses kart',
'console':r'game ?boy|gameboy|handheld|консол|掌机|游戏机|console|тетрис|tetris|俄罗斯方块',
}
rel=['2022-10-26','2022-12-22','2023-05-31','2027']
for k,p in kw.items():
    rx=re.compile(p,re.I)
    b=[[],[],[],[]]
    for r in rows:
        if rx.search(r.get('text') or ''):
            d=r['date']
            i=0
            while d>=rel[i]: i+=1
            b[i].append(r['n'])
    print(k,'| before Halloween',len(b[0]),b[0][:14],'| Halloween-Winter',len(b[1]),b[1][:8],'| to DLC',len(b[2]),b[2][:8],'| later',len(b[3]))
