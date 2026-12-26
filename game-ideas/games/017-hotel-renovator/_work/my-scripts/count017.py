import json,sys,re,collections
sys.stdout.reconfigure(encoding="utf-8")
p="D:/Omar Games/games/017-hotel-renovator/_work/reviews/raw.jsonl"
R=[json.loads(l) for l in open(p,encoding="utf-8")]
print("lines",len(R)); print("keys",list(R[0].keys())[:30])
pos=[d for d in R if d["n"].startswith("P")]; neg=[d for d in R if d["n"].startswith("N")]
print("pos",len(pos),"neg",len(neg))
tests={
"House Flipper named":r"house ?-?flipper|\bHF ?[12]?\b|хаус флиппер|флиппер|ハウスフリッパー|房产达人|房屋翻修|装修达人|하우스 ?플리퍼",
"chicken / hen / dice":r"chicken|\bhen\b|\bhens\b|chook|\bdice\b|poulet|poule\b|huhn|hühn|henne|kurczak|kura\b|kury\b|курица|куриц|петух|кость|кости|鸡|雞|닭|치킨|鶏|ニワトリ|にわとり|チキン|pollo|gallina|galinha|frango|slepic",
"ghost":r"ghost|fantôme|geist|duch|призрак|привиден|鬼|幽灵|유령|귀신|幽霊|おばけ|fantasma",
"bug / glitch / crash":r"\bbug|glitch|crash|\bbroken\b|fehler|absturz|stürz|plant[ée]|błęd|баг|вылет|вылета|崩溃|闪退|卡死|버그|튕|バグ|クラッシュ|フリーズ|chyb|errore|falla|error",
"elevator / lift":r"elevator|\blift\b|\blifts\b|ascenseur|aufzug|fahrstuhl|wind[aęy]\b|лифт|电梯|電梯|엘리베이터|엘베|エレベーター|ascensor|elevador|výtah",
"relax / calm / cozy":r"relax|calm|cozy|cosy|chill|zen\b|soothing|détend|détente|entspann|odpręż|relaks|рассла|успокаив|медитатив|залипат|залипа|放松|解压|治愈|休闲|힐링|癒|まったり|のんびり|tranquil",
"addictive / hours fly":r"addict|hours? (just )?(fl[ye]|go|gone|pass|later|disappear)|time fl|lose track|lost track|can'?t stop|süchtig|suchti|addicti|wciąg|uzależn|затягив|上头|沉迷|停不下来|중독|시간 가는|時間が|時間泥棒|中毒|ハマ",
"creative / choice / freedom":r"creativ|créativ|kreativ|творч|фантази|创意|自由|자유|창의|自由度|choice|choices|options|variety|customi[sz]|options|auswahl|möglichkeiten|choix|wybór|выбор|选择|多样|종류|種類",
"search / filter / favourites / pipette":r"search (bar|function|option|feature|box|tool)|\bsearch\b|filter|favou?rit|eyedrop|eye ?drop|pipette|пипетк|поиск|фильтр|吸管|搜索|收藏|筛选|스포이드|스포이트|검색|즐겨|検索|スポイト|お気に入り",
"DLC":r"\bdlcs?\b|длс|дополнени",
"repetitive / boring":r"repetiti|repetetiv|boring|monoton|same thing over|répétiti|ennuyeu|langweil|eintönig|nud[nz]|powtarzal|скучн|однообраз|无聊|重复|单调|枯燥|지루|반복|노가다|飽き|単調|つまら|aburrid|repetitiv",
"lag / fps / performance / hot":r"\blag|\bfps\b|frame ?rate|framerate|performan|optimi[sz]|stutter|ruckel|ruckl|лаг|фпс|оптимизац|卡顿|优化|掉帧|发热|최적화|프레임|렉|最適化|重い|カクつ",
"abandoned / no updates":r"abandon|no longer (updat|support)|not (being )?updated|no (more )?updates|dead game|stopped (updating|support)|заброш|放弃|弃坑|不更新|没更新|버려|방치|更新さ",
"motion sick / nausea / headache":r"motion ?sick|nause|dizz|headache|migraine|vomit|threw up|vertigo|укачив|тошн|голова (бол|кру)|3D ?晕|晕3D|晕|眩晕|멀미|어지|酔|übel|schwindel|motion blur",
"undo":r"\bundo\b|ctrl ?\+? ?z|rückgängig|撤销|되돌리",
"copy / duplicate":r"\bcopy\b|duplicat|copier|kopier|копир|复制|복사|コピー",
"snap / grid / align":r"\bsnap|\bgrid\b|align|ausricht|raster|сетк|对齐|网格|격자|그리드|グリッド|centre it|center it",
"multiplayer / co-op":r"multi ?player|co-?op\b|coop\b|with friends|mehrspieler|мультиплеер|кооп|联机|多人|멀티|협동|マルチ",
"story":r"\bstory\b|\bstoryline|campaign|histoire|geschichte|fabuł|сюжет|剧情|故事|스토리|ストーリー|historia|história",
"staff / hire / management":r"\bstaff\b|\bhire\b|\bhiring\b|employee|manage(ment)?\b|personal\b|mitarbeiter|personnel|personel|персонал|нанять|员工|经营|管理|직원|고용|경영|従業員|経営",
"wood / frame colour":r"wood(en)? (colou?r|tone|part|frame)|bed ?frame|frame colou?r|headboard|holz",
"graphics / looks":r"graphic|graphisme|grafik|grafika|график|画质|画面|画风|그래픽|グラフィック|gráfic|beautiful|gorgeous|visuals",
"before and after":r"before (and|&|/) ?after|before-after|avant ?/? ?après|vorher|до и после|前后对比|비포|ビフォー",
"dynamite / hammer / crowbar":r"dynamite|dynamit|hammer|crowbar|brecheisen|tnt\b|динамит|лом\b|молот|炸药|撬棍|锤|다이너마이트|망치|빠루|ダイナマイト|ハンマー|バール",
"price / sale / expensive":r"\bsale\b|discount|expensive|overpriced|full price|worth (the|its) (price|money)|\bprice\b|teuer|rabatt|cher\b|solde|скидк|дорог|цен[ауеы]\b|打折|价格|贵|할인|비싸|가격|セール|値段|高い",
"swimming pool / sauna / restaurant unused":r"\bpool\b|sauna|restaurant|бассейн|ресторан|泳池|餐厅|수영장|레스토랑|식당|プール|レストラン",
"mod":r"\bmods?\b|modding|mod\.io|мод[ыа]?\b|模组|모드|MOD",
}
def rate(name,rx):
    r=re.compile(rx,re.I)
    a=sum(1 for d in pos if r.search(d["text"] or "")); b=sum(1 for d in neg if r.search(d["text"] or ""))
    print(f"{name:45s} pos {a:5d} ({100*a/len(pos):4.1f}%)  neg {b:5d} ({100*b/len(neg):4.1f}%)  all {a+b} ({100*(a+b)/(len(pos)+len(neg)):4.1f}%)")
for k,v in tests.items(): rate(k,v)
c=collections.Counter(d["language"] for d in R); print(c.most_common(30))
import statistics as s
for n,g in (("pos",pos),("neg",neg)):
    h=[d["hours_then"] for d in g if isinstance(d.get("hours_then"),(int,float))]
    print(n,"median hours",s.median(h) if h else None,"max",max(h) if h else None, "n",len(h))
