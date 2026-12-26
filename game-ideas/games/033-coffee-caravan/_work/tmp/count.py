import re,json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
base='D:/Omar Games/games/033-coffee-caravan/'
R=[json.loads(l) for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8')]
themes={
'co-op/multiplayer':r'co-?op\b|coop|multi-?player|mulitplayer|multijoueur|multijugador|mehrspieler|zusammen spielen|联机|聯機|多人|双人|雙人|連線|连线|两个人玩|合作|マルチ|協力|2人|멀티|협동|кооп|мультипле|çok oyunculu|cooperativ|coopérat|wieloosobow',
'cute/look':r'\bcute|adorabl|pastel|lovely|charming|aesthetic|art ?style|mignon|niedlich|süß|bonit|lind[ao]|\bmon[ao]\b|可爱|可愛|画风|畫風|かわい|可愛い|귀여|귀엽|милы|мило|sevimli|tatlı|roztomil|graphics|graphism|grafik|gráfic',
'cosy/relax':r'cozy|cosy|co[zs]iness|relax|chill|calm|soothing|wholesome|gemütlich|entspann|détend|relaj|tranquil|休闲|休閒|轻松|輕鬆|治愈|治癒|放松|放鬆|解压|癒|まったり|ほのぼの|힐링|편안|уют|rahatlat|zen\b',
'plateup/overcooked/diner dash':r'plate ?-?up|over ?-?cooked|diner ?dash|分手厨房|分手廚房|胡闹厨房|胡鬧廚房|煮过头|煮過頭|オーバークック|오버쿡|速速上菜',
'short/content':r'too short|short game|more content|lack of content|not enough content|more recipes|more worlds|more levels|内容.{0,6}少|內容.{0,6}少|太短|较少|更多|콘텐츠|컨텐츠|ボリューム|内容量|contenido|contenu|trop court|zu kurz|mehr (inhalt|level|rezept)|more (maps|stuff|variety)|wish there (was|were) more|期待.{0,8}更新',
'repetitive':r'repetiti|monoton|same thing|boring|bored|gets old|get old|stale|重复|重複|单调|單調|无聊|無聊|腻|膩|同じ|飽き|作業|반복|지루|répétit|langweil|eintönig|однообраз|скучн|sıkıcı|samey',
'easy':r'too easy|very easy|pretty easy|easier|not challenging|no challenge|lack.{0,12}challenge|waiting for (the )?customers|太简单|太簡單|过于简单|很简单|簡單|没难度|沒難度|没什么难度|難度.{0,4}低|难度.{0,4}低|無難度|簡単|쉬[운워]|zu (leicht|einfach)|trop facile|muy fácil|demasiado fácil',
'restart':r'start(ing)? (all )?over|restart|back to the (beginning|start)|from the (beginning|start|first)|one (mistake|customer|order|failed)|single (failed )?(mistake|customer)|从头|從頭|重新开始|重来|重來|重头|最初から|처음부터|de zéro|recommenc|von vorne|empezar|desde el (inicio|principio)|с начала|сначала',
'controls':r'controls?\b.{0,60}(clunk|bad|awkward|annoy|wrong|difficult|terribl|frustrat|tedious)|pick(s|ed|ing)? up the wrong|wrong (item|thing|counter)|no mouse|mouse control|carpal|手感|拿错|拿錯|操作.{0,8}(差|不好|难|別扭|别扭)|操作性|隣.{0,8}(持|取)|鼠标|滑鼠|マウス',
'music/sound':r'music|soundtrack|\bost\b|sounds?\b|sound design|音乐|音樂|音效|\bbgm\b|曲|음악|musik|musique|música|музык|müzik',
'dogs':r'\bdogs?\b|pupp(y|ies)|狗|犬|わんこ|강아지|\bhund|chien|perr[oi]|собак|köpek',
'cats':r'\bcats?\b|kitt(y|ies|en)|猫|貓|ねこ|ネコ|고양이',
'deck/controller':r'steam ?deck|controller|gamepad|手柄|手把|コントローラ|パッド|컨트롤러|패드|manette|mando',
'money useless':r'nothing (left )?to (buy|spend)|too much money|money.{0,40}(useless|pointless|nothing)|钱.{0,8}(没|溢|多)|錢.{0,8}(沒|溢|多)|お金が余|swim in cash|run out of things to buy',
'youtube music':r'youtube|copyright',
}
for k,p in themes.items():
    c=re.compile(p,re.I); a=[r for r in R if c.search(r['text'])]
    print('%-32s all %4d  pos %4d  neg %3d'%(k,len(a),sum(r['kind']=='positive' for r in a),sum(r['kind']=='negative' for r in a)))
