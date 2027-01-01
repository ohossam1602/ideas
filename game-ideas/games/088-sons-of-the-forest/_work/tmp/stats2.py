import json,re,collections
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in rows if r['kind'].startswith('n')]; pos=[r for r in rows if r['kind'].startswith('p')]
for name,s in (('N',neg),('P',pos)):
    b=collections.Counter()
    for r in s:
        h=float(r['hours_then'] or 0)
        b['<2' if h<2 else '2-10' if h<10 else '10-30' if h<30 else '30-100' if h<100 else '100+']+=1
    hs=sorted(float(r['hours_then'] or 0) for r in s)
    print(name,len(s),dict(b),'median',hs[len(hs)//2],'refunded',sum(bool(r.get('refunded')) for r in s),'lenmedian',sorted(len(r['text']) for r in s)[len(s)//2])
L={
'empty wide':r'\bempty|emptiness|barren|too (big|large|huge)|walking sim|running sim|long walk|running around|walk(ing)? (around|for)|空旷|太大|跑图|赶路|跑路|пуст|огромн|ходить|бегать|бежать|leer|laufen|vide\b|trop grand|boş|çok büyük|vac[ií]|vazi|demasiado grande|텅|너무 (커|넓)|広すぎ|pust',
'easy/loot':r'too easy|no challenge|plenty|abundan|plentiful|respawn|everywhere|way too much (food|loot)|легк|просто[йе]|изобил|дохрен|刷新|物资|太简单|zu (einfach|leicht)|trop facile|kolay|f[aá]cil',
'combat':r'combat|fight|block|parry|stun|hitbox|бой|боев|бо[её]вк|战斗|打击|格挡|kampf|dövüş|savaş|lutador|전투|walk[iaę]',
'performance':r'fps|perform|optimi|lag|stutter|frame|оптимиз|фпс|优化|帧|卡顿|optimierung|프레임|최적화|optymal',
'save/crash':r'crash|lost (my|our|all|the) (save|progress)|autosave|auto-save|auto save|corrupt|вылет|сохранен|闪退|存档|自动保存|absturz|speicher|plant[eé]|sauvegarde|çök|kayıt|저장|튕|セーブ',
'caves':r'cave|bunker|пещер|бункер|洞穴|山洞|地堡|höhle|grotte|mağara|cueva|caverna|동굴|벙커|洞窟|jaskin',
'guidance':r'no (guidance|direction|explanation|tutorial|idea what|hint|clue)|look(ed|ing)? (it )?up|youtube|wiki|guide|walkthrough|гайд|ютуб|攻略|指引|引导|anleitung|rehber|tuto|공략|porad',
'animation':r'animation|анимац|动画|애니|アニメ',
'price':r'price|\$|€|refund|worth (the|it)|not worth|money|цен[аыу]|деньг|возврат|钱|价格|退款|原价|打折|geld|preis|para\b|fiyat|argent|prix|dinero|dinheiro|돈|환불|pieni',
'inventory/UI':r'inventory|backpack|\bUI\b|hotbar|hotkey|инвентар|рюкзак|背包|物品栏|快捷|inventar|rucksack|envanter|inventaire|인벤|가방',
'guns':r'\bgun|pistol|shotgun|firearm|rifle|оруж|пистолет|дробовик|枪|waffe|silah|arme\b|총',
'GPS':r'\bgps\b|маркер|точк|导航|定位',
'boss':r'boss|босс|首领',
'forest3':r'forest 3|third game|森林3|森林之子2|третий|3rd game',
'dark':r'too dark|so dark|pitch black|darkness|can.t see|темно|太暗|太黑|dunkel|karanlık|sombre|어두|暗',
'notscary':r'not scary|isn.t scary|never scared|less scary|not (even )?(a )?horror|lost the horror|не страшно|нестрашн|不(恐怖|吓人|可怕)|nicht gruselig|korkun',
'Kelvin':r'kelvin|кельвин|келвин|凯文|卡尔文|켈빈|ケルビン|开尔文|克爾文|кевин|凯尔文',
'Virginia':r'virginia|виргини|вирджини|弗吉尼亚|维吉尼亚|버지니아|ヴァージニア|バージニア|三腿|三条腿|女友|ginn',
'friends':r'friend|co-?op|multiplayer|together|buddy|друз|друг|компани|кооп|朋友|联机|兄弟|基友|freund|zusammen|koop|arkadaş|amis|ami\b|ensemble|amigo|amici|znajom|kumpl|친구|같이|友達|フレンド|kamar|přátel',
'graphics':r'graphic|beautiful|visual|gorgeous|stunning|scenery|график|красив|картинк|画面|画质|风景|美|grafik|schön|güzel|görsel|graphisme|magnifique|gr[aá]fic|hermos|bonito|lind|그래픽|グラフィック|綺麗|piękn',
'building':r'build|log cabin|construct|строи|постро|建造|造房|建家|盖房|建房|基地|bauen|bau|inşa|ev yap|construi|constru|budow|건축|建築|拠点|집',
'sound':r'sound|music|audio|radio|звук|музык|радио|音乐|音效|声音|收音机|sound|musik|ses|müzik|son\b|musique|sonido|m[uú]sic|소리|음악|サウンド|音楽|dźwięk',
'seasons':r'season|winter|snow|spring|autumn|сезон|зим|снег|季|冬|jahreszeit|schnee|mevsim|kış|saison|hiver|neige|estacion|invierno|inverno|계절|겨울|冬|zima|śnieg',
'AI/enemies':r'\bai\b|cannibal|mutant|enem(y|ies)|каннибал|канибал|мутант|враг|ии\b|野人|食人|变种|怪物|kannibal|gegner|yamyam|ennemi|cannibale|can[ií]bal|식인|뮤턴트|人食い|kanibal',
'fear':r'scar|horror|terrif|creepy|spook|fear|страшн|хоррор|жутк|ужас|恐怖|吓|害怕|grusel|angst|korku|peur|horreur|terror|miedo|medo|무서|공포|怖|ホラー|strasz|horror',
'vehicles':r'golf|glider|unicycle|scooter|zip ?line|raft|гольф|дельтаплан|планер|моноколес|高尔夫|滑翔|独轮车|绳索|平衡车|drachen|planör|deltaplane|ala delta|카트|글라이더|グライダー|ゴルフ',
'updates/devs':r'update|patch|devs?\b|developer|обнов|разраб|更新|制作组|开发者|entwickler|güncelleme|geliştirici|mise à jour|développeur|actualiz|desarrollador|atualiza|desenvolvedor|업데이트|개발|アップデート|開発|aktualiz',
'story praise':r'(good|great|nice|interesting|amazing|cool|love|best|intriguing) (story|lore|plot)|story is (good|great|interesting|nice|cool|amazing)|(хороший|интересный|крутой|отличный) сюжет|剧情(不错|很好|好)|gute (story|geschichte)|hikayesi (güzel|iyi)',
}
for k,p in L.items():
    rx=re.compile(p,re.I)
    print(f"{k:16} N {sum(bool(rx.search(r['text'])) for r in neg):4}  P {sum(bool(rx.search(r['text'])) for r in pos):4}")
