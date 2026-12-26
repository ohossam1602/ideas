import json,re,sys,collections
sys.stdout.reconfigure(encoding="utf-8")
P="D:/Omar Games/games/007-fast-food-simulator/_work/reviews/raw.jsonl"
rows=[json.loads(l) for l in open(P,encoding="utf-8")]
rows=[r for r in rows if r.get("n")]
print("rows",len(rows),collections.Counter(r["n"][0] for r in rows))
lang=collections.Counter(r["language"] for r in rows); print(lang.most_common(25))
T={
"abandoned / no updates":r"abandon|no update|dead game|not updat|updates?\b.{0,40}(slow|stopp|month|year|never|none|nothing)|(month|year)s?.{0,40}updat|no communicat|radio silen|放棄|弃坑|棄坑|不更新|没更新|沒更新|跑路|停更|更新.{0,8}(慢|停|没|沒|없)|업데이트|abandonn|mise à jour|verlassen|keine updates|update(s)? (mehr|seit)|actualiza|atualiza|заброш|обновл|güncelle|放置|アップデート|アプデ|更新",
"solo too hard / need cook":r"\bsolo\b|alone|by yourself|by myself|single ?player|1 player|one person|\bcook(s)?\b.{0,40}(hire|npc|ai|staff|employee|role)|(hire|npc|ai|staff|employee|role).{0,40}\bcooks?\b|单人|單人|一个人|一個人|自己玩|厨师|廚師|혼자|솔로|alleine|allein|solista|sozinho|en solitario|tout seul|seul\b|один|одному|соло|tek başına|tek kişi|ソロ|一人|1人",
"boring / repetitive / little content":r"boring|bored|repetiti|same thing|monoton|content|nothing to do|nothing left|grind|无聊|無聊|重复|重複|内容|內容|지루|반복|컨텐츠|콘텐츠|langweil|eintönig|wiederhol|inhalt|ennuy|répétit|contenu|aburrid|repetitiv|contenido|скучн|однообраз|контент|sıkıcı|içerik|tekrar|飽き|単調|コンテンツ",
"AI art / AI":r"\bai (art|slop|gen|image|thumbnail|logo|cover|picture|banner)|ai-gen|generative|generated|\bAI\b.{0,30}(art|cover|thumb|logo|capsule)|(art|cover|thumb|logo|capsule).{0,30}\bAI\b|AI图|AI圖|AI绘|生成AI|AI生成|ИИ|нейросет|\bKI\b|\bIA\b",
"motion sickness":r"motion ?sick|nause|dizz|sick to|vomit|throw up|headache|3D晕|3d暈|晕3|暈3|晕车|暈車|头晕|頭暈|晕|暈|멀미|어지|motion|reisekrank|übel|schwindel|mal de tête|cinétose|nausée|mareo|marea|náusea|enjoo|тошн|укачив|голова (болит|кружит)|mide bulan|baş (ağr|dön)|酔",
"price":r"\$ ?\d+|price|expensive|overpriced|not worth|worth the|\bsale\b|discount|refund|贵|貴|价格|價格|打折|退款|비싸|가격|할인|환불|teuer|preis|\bsale\b|cher\b|prix|solde|caro|precio|preço|promo|дорог|цен[аыу]|скидк|pahalı|fiyat|indirim|高い|値段|セール",
"friends / co-op":r"friend|co-?op|multiplayer|together|朋友|好友|联机|聯機|多人|친구|멀티|같이|freund|zusammen|\bami(s|e|es)?\b|multijoueur|amig|cooperativ|друз|друг|коопер|arkadaş|友達|フレンド|マルチ|協力|みんな",
"staff useless / buggy":r"(cashier|staff|employee|worker|npc|busser|server|waiter|restocker|helper)s?.{0,80}(useless|stuck|stand|bug|glitch|nothing|stupid|dumb|slow|broken|idle)|(useless|stuck|dumb|stupid|broken).{0,60}(cashier|staff|employee|worker|npc|busser|server|waiter|restocker)|收银员.{0,20}(卡|没用|不)|员工.{0,20}(没用|蠢|卡|笨|废)|員工.{0,20}(沒用|蠢|卡|笨|廢)|직원|알바",
"real job / realism":r"mcdonald|burger king|wendy|real (life )?(job|work)|worked (in|at)|work(ed|ing)? (in|at) (a )?(fast food|mcd)|realis|麦当劳|麥當勞|真实|真實|맥도날드|현실|알바|realist|réalis|макдо|реалис|gerçek|マクドナルド|マック|リアル",
"crash / performance / bugs":r"crash|lag|\bfps\b|freez|stutter|optimi[sz]|performance|disconnect|won.?t (launch|load|start|open)|black screen|闪退|閃退|崩溃|崩潰|卡顿|卡頓|掉线|優化|优化|튕|렉|최적화|absturz|abstürz|ruckel|plant(e|age)|bug|вылет|лаг|оптимиз|çök|kasma|donma|落ち|クラッシュ|重い|バグ",
"trolls / kicked":r"troll|grief|kick|\bban(s|ned|ning)?\b|random(s| people| players)|toxic|捣乱|搗亂|踢|封禁|강퇴|트롤|rauswerf|gekickt|expuls|тролл|кик|атıl|荒らし|キック",
"music missing":r"music|radio|音乐|音樂|노래|음악|musik|musique|música|музык|müzik|BGM|音楽",
"food vanishes overnight":r"disappear|vanish|despawn|overnight|next day.{0,40}(gone|lost)|(gone|lost).{0,40}next day|消失|不见|不見|사라|verschw|disparu|desapare|исчез|пропад|kaybol|消え",
"unwrap burger":r"unwrap|un-wrap|re-?open|open.{0,20}wrapped|拆开|拆開|auspack|déball|desenvol|разверн|развор",
"custom orders unrealistic":r"set menu|combo|custom(i[sz]e|i[sz]ed|er)?.{0,30}(burger|order|menu)|套餐|세트|menü|\bmenu\b|sauce",
"addictive / time":r"addict|hours (flew|go|pass|were|gone)|time fl|one more day|can.?t stop|hooked|上瘾|上癮|沉迷|중독|시간 가는|süchtig|addicti|vici(o|ante)|затяг|bağımlı|中毒|時間.{0,6}(溶|忘|あっと)",
"funny / laughing":r"laugh|funny|hilarious|chaos|chaotic|lol\b|haha|搞笑|好笑|欢乐|歡樂|哈哈|웃|재밌|lustig|lachen|chaot|drôle|rire|rigol|gracios|risa|divert|engraç|смеш|весел|ржа|komik|eğlence|笑",
"relax / easy mode":r"relax|chill|cozy|cosy|calm|easy mode|on easy|zen\b|meditat|简单模式|簡單|休闲|休閒|放松|放鬆|힐링|쉬움|entspann|détend|relajan|relaxan|расслаб|rahatla|イージー|のんびり",
"satisfying / flow":r"satisf|rhythm|\bflow\b|efficien|organi[sz]|optimi[sz]e (the|my|your|our) (kitchen|work|layout)|满足|滿足|成就感|효율|뿌듯|befriedig|satisfais|satisfact|удовлетв|tatmin|達成感|効率",
"progress / unlock":r"unlock|level up|level \d+|progress|解锁|解鎖|升级|升級|等级|等級|레벨|해금|freischalt|débloq|niveau|desbloq|nivel|nível|открыва|уров|seviye|アンロック|解放|レベル",
}
for k,p in T.items():
    rx=re.compile(p,re.I|re.S)
    n=[r for r in rows if r["n"][0]=="N" and rx.search(r["text"])]
    q=[r for r in rows if r["n"][0]=="P" and rx.search(r["text"])]
    print(f"{k:42s} N {len(n):4d} ({len(n)/1032*100:4.1f}%)  P {len(q):4d} ({len(q)/999*100:4.1f}%)  top helpful N:",[(r['n'],r['helpful']) for r in sorted(n,key=lambda r:-r['helpful'])[:4]])
