import json,re,statistics as s,collections
R=[json.loads(l) for l in open('../_work/reviews/raw.jsonl')] if 0 else [json.loads(l) for l in open('reviews/raw.jsonl')]
print(len(R),R[0].keys())
K={
'friends':r'friend|friends|buddy|buddies|co-?op|朋友|好友|基友|друз|друг|кооп|arkadaş|amig|freund|kumpel|親友|フレンド|友達|친구|copain|amici|znajom|kolega|друзями',
'workshop':r'workshop|创意工坊|創意工坊|工坊|мастерск|майстерн|atölye|ワークショップ|창작마당|oficina|taller',
'music':r'music|soundtrack|ost\b|音乐|音樂|bgm|配乐|музык|саундтр|müzik|música|musik|音楽|음악|musique',
'update':r'free (level|update|map|content|dlc)|still (updat|add|support)|new levels|持续更新|还在更新|更新|обновл|güncelle|atualiz|actualiz|アップデート|업데이트',
'freeways':r'different way|multiple way|many ways|shortcut|skip|cheese|solve.{0,20}way|爬墙|日墙|跳关|捷径|不唯一|多种|разными способ|несколько способ|срез|скип|обойти|farklı yol|ショートカット|여러 방법|different solution|multiple solution',
'climb':r'climb|爬|карабк|залез|лазать|лазить|tırman|escal|kletter|登|기어',
'kids':r'\bkids?\b|\bson\b|daughter|child|孩子|儿子|女儿|дет(и|ьм|ей)|сын|дочк|çocuk|filho|hijo|kinder|sohn|子供|아이',
'skins':r'skin|costume|customi[sz]|皮肤|换装|скин|костюм|kostüm|kıyafet|スキン|스킨|outfit',
'sick':r'motion.?sick|nausea|nauseou|dizz|headache|晕3d|3d晕|晕|头晕|眩晕|укач|тошн|mide|baş dön|enjoo|mareo|mare[ao]|übel|酔|멀미|어지|throw up|vomit',
'controls':r'control|clunky|clumsy|操作|手感|управлен|kontrol|controle|steuerung|操作|조작|controles',
'online':r'lag\b|laggy|disconnect|connect|server|ping|latency|联机|掉线|延迟|卡顿|连接|服务器|加速器|лаг|пинг|сервер|соедин|bağlan|sunucu|conex|verbind|接続|회선|렉',
'linux':r'linux',
'boxes':r'口口|方块|方框|乱码|□',
'download':r'自动下载|automatic.{0,20}download|auto.?download|downloads? .{0,30}(map|workshop)|下载.{0,20}(地图|工坊)|скачива',
'short':r'too short|short game|few levels|太短|关卡太少|关卡少|мало уровн|короткая|kısa|muito curto|corto|kurz',
'alone':r'alone|solo|by yourself|single.?player|一个人|单人|один|одному|одиноч|соло|tek başı|sozinho|solo|allein|一人|혼자',
'savemid':r'no save|save.{0,20}(mid|progress)|checkpoint|存档|保存|сохран|чекпо|kayıt|セーブ|저장',
'kicked':r'kick|toxic|踢出|被踢|踢|кик|токсич|atılı|expuls',
'achiev':r'achievement|成就|достижен|ачив|başarım|conquista|logro|erfolg|実績|도전',
'cam':r'camera|镜头|视角|камер|kamera|câmera|cámara|カメラ|시점',
'splitscreen':r'split.?screen|分屏|同屏|разделен|bölünmüş|tela dividida|pantalla dividida|画面分割|화면 분할',
'crash':r'crash|闪退|崩溃|вылет|çök|crasha|abstürz|白屏|黑屏|freez',
'price':r'price|expensive|worth|sale|贵|打折|原价|促销|史低|цен|скидк|fiyat|indirim|preço|promo|precio|preis|セール|할인',
'laugh':r'laugh|hilarious|funny|笑|смеш|смея|ржа|угар|komik|gülme|engraçad|rir|divertid|lustig|lach|웃|笑',
'nostalgia':r'childhood|nostalg|小时候|童年|детств|çocuklu|infância|infancia|kindheit|어릴',
'pc':r'low.?end|potato|слаб(ом|ый|ых) (пк|ком)|低配|配置要求|集显|düşük sistem|pc fraco',
}
for kind in ('bad','good','negative','positive'):
    X=[r for r in R if r['kind'] in (kind,)]
    if not X: continue
    print('==',kind,len(X),'median h',s.median([r['hours_total'] or 0 for r in X]), 'median then', s.median([r['hours_then'] or 0 for r in X]))
    for k,p in K.items():
        c=sum(1 for r in X if re.search(p,r['text'],re.I))
        print(f'  {k:12}{c:5} {100*c/len(X):.0f}%')
    print(collections.Counter(r['language'] for r in X).most_common(12))
    print(sorted(collections.Counter(r['date'][:4] for r in X).items()))
