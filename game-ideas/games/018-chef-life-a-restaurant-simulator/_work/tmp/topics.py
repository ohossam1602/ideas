import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n')]
T={
'desserts/drinks':r'desserts?\b|dessert|nachtisch|nachspeise|süßspeis|десерт|sobremesa|postre|甜点|甜品|甜點|デザート|디저트|\bdrinks?\b|cocktail|getränk|напит|bebida|boisson|饮料|饮品|飲料|酒水|음료|bar\b.{0,40}(use|nothing|work)|bakery|pastr(y|ies)|cakes?\b|gâteau|蛋糕',
'co-op/multiplayer':r'co-?op\b|multi-?player|multiplay|mehrspieler|koop\b|together with (a )?friend|with (my )?friends|联机|聯機|多人|双人|雙人|합동|멀티|협동|кооп|мультиплеер|multijoueur|multijugador|multiplayer|à deux|a deux|zu zweit|coopérat|cooperat',
'ultrawide':r'ultra-?\s?wide|21:9|32:9|3440|5120|1440p|带鱼屏|帶魚屏|超宽|超寬|widescreen|wide screen|breitbild|울트라와이드|와이드',
'cooking simulator':r'cooking sim(ulator)?|cook(ing)? simulator|料理模拟|烹饪模拟|料理模擬|烹飪模擬|쿠킹 ?시뮬|кукинг|кукін|симулятор готовки|симулятора? (по)?вара|overcooked|煮糊|分手厨房|胡闹厨房|胡鬧廚房|오버쿡',
'motion sickness':r'motion.?sick|nausea|nauseous|seasick|dizz|headache|übel|schwindel|kopfschmerz|mal de (crâne|tête)|укачива|тошн|晕3d|3d晕|眩晕|头晕|頭暈|晕|暈|멀미|mareo|enjoo|酔',
'dishwasher/dishes':r'dish ?wash|wash(ing)? (the |my )?(dish|pan|pot|plate)|do(ing)? (the )?dishes|spülmaschine|geschirrsp|abwasch|abspül|spülen|посудомо|мыть посуду|мойк|lave-?vaisselle|vaisselle|lavar (a )?(lou|pan|pra|plat|cazuel)|louça|lavaplatos|洗碗|洗锅|洗鍋|설거지|皿洗|洗盘',
'manual save':r'manual(ly)? sav|save (manually|when|anywhere|any ?time|at any|my game|button|option|feature)|can(no|\')?t save|no save|speicher(n|punkt|stand)|手动存档|手動存檔|存档|存檔|сохранени|sauvegard|guardar|salvar|저장|세이브|セーブ',
'abandoned/no updates':r'abandon|no (more |longer |new |further )?(update|support|patch)|not (been )?(updated|patched)|never (been )?(fixed|patched|updated)|stopped (updating|supporting|developing)|dead game|不更新|停更|弃坑|棄坑|弃更|烂尾|跑路|不再更新|没有更新|更新了|업데이트|방치|aufgegeben|keine updates|weiterentwick|заброш|забро|забил|поддержк|laissé tomber|à l\'abandon|plus de mise|アップデート',
'price/dlc':r'\bdlcs?\b|price|pric(e)?y|expensive|overpriced|full price|on sale|discount|worth the money|refund|\$ ?\d|\d ?€|€ ?\d|teuer|preis|sale\b|цен[аеуы]|скидк|дорог|promo|cher\b|prix|caro|preço|precio|打折|折扣|原价|价格|價格|太贵|太貴|할인|가격|セール|値段',
'bugs':r'\bbugs?\b|buggy|glitch|softlock|soft-?lock|crash|stuck|freez|frozen|broken|unplayable|fehler|absturz|hängt|hängen|kaputt|баг|вылет|завис|застр|залип|bug(s|ué|gé)|bloqu|plant(e|é)|trava|卡死|卡住|闪退|閃退|崩溃|崩潰|恶性|死机|卡bug|버그|오류|튕|멈|バグ|フリーズ|不具合',
'controls/ui':r'control(s|ler)?\b|keybind|key ?bind|keyboard|mouse|\bui\b|\bui/ux|interface|gamepad|controller|clunky|steuerung|tastatur|maus|bedienung|управлени|интерфейс|клавиатур|геймпад|contrôle|commande|manette|clavier|souris|ergonom|controle|teclado|mando|操作|按键|按鍵|手柄|键盘|鍵盤|鼠标|滑鼠|界面|介面|조작|키보드|마우스|패드|인터페이스|操作性|コントローラ|キーボード',
'tutorial':r'tutorial|тутор|обучени|tutoriel|didacti|教程|教学|教學|튜토리얼|チュートリアル',
'repetitive/boring':r'repetit|boring|bored|dull|tedious|monoton|grind|langweil|eintönig|скучн|однообраз|рутин|ennuy|répétit|lassant|repetitiv|chato|entedia|cansativ|aburrid|无聊|無聊|枯燥|重复|重複|单调|乏味|腻|지루|노가다|반복|질리|飽き|単調|作業',
'stress/time':r'stress|hectic|time pressure|rush(ed)?\b|overwhelm|not relax|zeitdruck|hektik|стресс|напряж|устал|estres|estress|手忙脚乱|手忙腳亂|时间不够|來不及|来不及|紧张|緊張|压力|壓力|忙不过来|累|바쁘|시간이 부족|힘들|스트레스|忙し|時間が足',
'relax':r'relax|chill|cozy|cosy|calm|no pressure|at (your|my) own pace|entspann|gemütlich|расслаб|спокойн|уютн|détend|détente|relaxant|zen|relaxa|tranquil|休闲|休閒|放松|放鬆|轻松|輕鬆|悠闲|解压|解壓|治愈|慢慢|힐링|여유|편안|느긋|癒|のんびり|まったり',
'addictive/time':r'addict|one more day|just one more|time fl(ies|ew)|lost track|hours (flew|passed|went|later)|hooked|can(\'|no)?t stop|suchtfaktor|süchtig|sucht\b|затяг|залип|не оторва|addictif|accro|viciante|vicia|vício|adictiv|engancha|上头|上頭|沉迷|停不下来|停不下來|时间过|時間過|不知不觉|不知不覺|再来一天|再玩一天|중독|시간 가는|시간가는|시간 순삭|순삭|ハマ|時間泥棒|やめられ|止まら',
'plating/decor':r'plat(ing|e design)|decorat|customi[sz]|arrange (the )?(food|plate)|anrichten|anricht|dekor|deko\b|gestalt|einricht|сервиров|декор|подач|оформл|dressage|dresser|décor|personnalis|decora|personaliza|empratamento|emplatado|摆盘|擺盤|装修|裝修|装饰|裝飾|捏脸|플레이팅|인테리어|꾸미|꾸밀|盛り付け|盛付|内装',
'assistants too able/dull':r'(sous|assistant|helper|chefs?|cooks?|commis).{0,80}(faster|too good|do everything|does everything|nothing (left )?to do|everything for|by themselves|on their own|take over|boring)|(副厨|助手|帮厨|幫廚|小弟|员工|厨师|三个|徒弟).{0,40}(满级|全部|都做|自己做|无聊|太强|太快|不用|自动|什么都|代替|包办)|전부 다|알아서',
'staff nag/moods':r'nag|complain|whin(e|ing|y)|annoying (voice|kassim|chef|staff)|kass?im|mood|morale|nothing to do|bossy|sulk|jammer|meckern|nerv(t|en|ig)|настроени|ноет|ноют|жалу|humeur|se plaign|râl|reclam|humor|quejan|抱怨|心情|情绪|情緒|士气|闹脾气|鬧脾氣|催|罢工|罷工|기분|불만|짜증|징징|機嫌|文句',
'prep vanishes':r'(prep|prepared|mise|everything|food|ingredients|inventory|items|counter).{0,80}(disappear|vanish|gone|lost|lose|loose|delete|wiped|wipe|reset|thrown away|throw away)|(disappear|vanish|gone|lose|loose|wiped).{0,60}(prep|service|open)|verschwind|weg\b|исчез|пропад|пропал|disparai|disparaî|desaparec|somem|sumiu|消失|没了|沒了|清空|清零|不见了|不見了|사라|없어지|消え|なくな',
'few guests':r'(empty|only|few|one|two|1|2|three|3).{0,30}(table|customer|guest|people|client)s?|ghost town|leer(es|e)? restaurant|wenig(e)? (gäste|kunden)|пуст(ой|ует|ые) (зал|ресторан|стол)|мало (гостей|клиент|посетител)|peu de clients|poucos clientes|客人(太)?少|客流|没几桌|就几桌|两桌|兩桌|一桌|손님이? (너무 )?(적|없)|客(が|は)少',
'learn cooking':r'learn(ed|ing|t)? (to |how to |real |some )?(cook|recipe|dish)|in real life|irl\b|at home|cook(ed)? (this|it|the|for)?.{0,20}(real|home)|real(ly)? cook|echte(s|n)? (kochen|rezept|leben)|nachkoch|в реальн|в жизни|вживую|dans la (vraie )?vie|en vrai|na vida real|en la vida real|现实|現實|真实|真實|学会|學會|学做|实际|현실|실제|진짜 요리|現実|実際|本当に料理',
'hungry/tasty':r'hungry|hunger|mouth.?water|delicious|tasty|appeti|yummy|lecker|аппетит|голод|вкусн|faim|appétiss|alléch|fome|delicios|água na boca|hambre|rico\b|饿|餓|馋|饞|好吃|食欲|食慾|香\b|배고|맛있|군침|お腹|美味し|おいし|腹が',
'realism':r'realis|realit|authentic|step.?by.?step|steps|detail|actual(ly)? cook|real (kitchen|cook|recipe|chef)|realität|авторск|реалист|подробн|детал|проработ|réalis|détail|realis(t|m)|detalh|detall|步骤|步驟|细节|細節|还原|還原|拟真|擬真|写实|流程|현실적|사실적|디테일|과정|リアル|本格|工程|手順',
}
only=sys.argv[1:]
for k,p in T.items():
    if only and k not in only: continue
    rx=re.compile(p,re.I)
    N=[r['n'] for r in rows if r['n'][0]=='N' and rx.search(r['text'])]
    P=[r['n'] for r in rows if r['n'][0]=='P' and rx.search(r['text'])]
    print(f'{k:28s} neg {len(N):4d}/476 ({len(N)*100/476:4.1f}%)  pos {len(P):4d}/1000 ({len(P)/10:4.1f}%)')
    if only: print(' ',' '.join(N)); print(' ',' '.join(P))
