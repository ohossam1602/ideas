import json, re, glob, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
keep=set()
for f in glob.glob("reviews/*-*.txt"):
    for line in open(f,encoding="utf-8"):
        m=re.match(r"\[([NP]\d+) \|",line)
        if m: keep.add(m.group(1))
R=[json.loads(l) for l in open("reviews/raw.jsonl",encoding="utf-8")]
R=[r for r in R if r["n"] in keep]
T={
"L1chase/stealth": r"chas(e|ing|es)|stealth|hid(e|ing)\b|sneak|escap|прят|скрыт|убега|погон|стелс|persecu|escond|cache|poursuite|skrada|gonit|kovala|saklan|verfolg|versteck|追逐|躲|潜行|추격|숨",
"L2art/graphics": r"graphic|art ?style|artstyle|visual|beautiful|gorgeous|looks? (great|good|amazing|nice)|графи|рисовк|визуал|красив|графон|стилистик|gr[aá]fic|bonito|hermos|graphis|graphique|visuel|grafik|grafika|grafica|görsel|ładn|piękn|Optik|schön|画面|画质|美术|画风|建模|그래픽|그림|グラフィック",
"L3puzzle": r"puzzle|riddle|загадк|головоломк|пазл|énigme|enigme|casse.t[eê]te|rompecabeza|acertijo|quebra.cabe|bulmaca|zagadk|łamigłów|Rätsel|谜|解密|퍼즐|enigm|rompicap|hádank|パズル|謎",
"L4better than 1": r"better than (the )?(first|1|one\b|original|hn ?1|hello neighbor ?1)|than the first|than hn1|improvement (over|from|on) the (first|original|1)|лучше (чем )?(перв|1)|чем перв|по сравнению с перв|mejor que (el )?(1|primer|uno)|mieux que (le )?(1|premier)|lepsz\w+ (niż|od) |melhor (que|do que) (o )?(1|primeiro)|besser als (der |die |das )?(1|erste|Vorg)|ilk (oyun|seri)\w* (göre|daha)|birinci\w* (göre|daha)|比一代|比1代|比第一|1보다|전작보다",
"L5story": r"\bstory|\blore\b|mystery|plot\b|сюжет|истори|\bлор\b|тайн|histor|histoire|fabuł|hikaye|Geschichte|剧情|故事|스토리|storia|příběh|ストーリー",
"L6houses/town": r"(several|different|more|new|multiple|various) (houses|neighbo|characters|enemies|places|levels|locations)|variety|\btown\b|open world|разн\w+ (дом|сосед|персонаж|локац)|город|открыт\w+ мир|varios (vecinos|casas)|vecinos|voisins|różn\w+ (sąsiad|dom)|sąsiad(ów|ami)|komşular|verschiedene|邻居们|마을|이웃들",
"L7music/sound": r"music|soundtrack|\bsound(s| design)?\b|музык|звук|саундтрек|m[uú]sica|sonido|musique|muzyk|dźwięk|müzik|Musik|音乐|音效|配乐|음악|사운드|bgm|音楽",
"L8atmosphere": r"atmospher|\bvibe|\bmood|creepy|cozy|cosy|атмосфер|уютн|жутк|ambian|ambiente|atm[oó]sfera|klimat|atmosfer|Atmosphäre|氛围|气氛|분위기|雰囲気",
"L9guest/forest": r"\bguest\b|forest|\bcrow|raven|Гост|гост[ьяюе]|в лес|лесу|лесом|ворон|invit[ée]|for[eê]t|invitado|bosque|gość|\blas(ie|u)\b|misafir|orman|\bGast\b|\bWald|客人|森林|乌鸦|까마귀|숲",
"L10patches": r"\bpatch(es|ed)?\b|\bupdate(s|d)?\b|патч|обнов|parche|actualiza|mise[s]? à jour|aktualizac|łatk|güncell|yama\b|Update|更新|补丁|패치|업데이트|アプデ",
"L11kids/family": r"my (\d+ ?(yr|year)s?[ -]old )?(son|daughter|kids?|child|children|brother|sister)|for (kids|children)|with my (kid|child|son|daughter)|family.friendly|мо[йя] (сын|дочь|ребен|ребён)|для детей|mi (hijo|hija)|para niños|mon (fils)|ma fille|pour (les )?enfants|dla dzieci|mój syn|moja córka|çocuklar için|für Kinder|mein(e)? (Sohn|Tochter|Kind)|适合小孩|适合儿童|아이(들)?에게",
"L12animation": r"animation|cut.?scene|cinematic|анимац|катсцен|кат.сцен|animaci|cinemática|cinématique|animacj|przerywnik|animasyon|Zwischensequenz|动画|过场|애니메이션|컷신",
"L13cat/dog": r"\bcats?\b|\bdogs?\b|\bpet(ting)? the|\bкот|\bкошк|\bсобак|\bпс[ау]\b|котик|собачк|\bgato\b|\bperro|\bchat\b|\bchien|\bkot(a|ek|ka)?\b|\bpies\b|\bpsa\b|kedi|köpek|Katze|\bHund|猫|狗|고양이|강아지",
"L14mods": r"\bmods?\b|\bmodd(ing|ed)|\bмод(ы|ов|а|ом|ами)?\b|modów|mody\b|模组|模組",
"D1short/price": r"\bshort\b|price|expensive|overpriced|not worth|\$ ?[0-9]{2}|[0-9]{2} ?(\$|€|£|dollar|usd|euro|buck)|waste of money|refund|коротк|быстро (прош|проход)|дорог|\bцен[аыу]\b|не стоит (своих |этих )?денег|деньг|\bcorto|\bcaro\b|precio|\bcourt\b|\bcher\b|\bprix\b|krótk|drog[oaie]|\bcena\b|kısa|pahalı|fiyat|\bkurz|teuer|Preis|短|贵|价格|짧|비싸|비쌈|가격|curto|preço|高い",
"D2bugs": r"bug|glitch|crash|broken|soft.?lock|\blag|\bfps\b|optimi[sz]|freez|stutter|баг|глюч|вылет|лага|зависа|оптимиз|сломан|fallo|error|bogue|plant(e|age)|błęd|błąd|zawiesz|zacina|hata|çök|kasma|Fehler|Absturz|abstürz|闪退|优化|穿模|卡死|버그|렉|튕|バグ",
"D3ai": r"\bAI\b|\bA\.I\.|artificial int|neighbou?rs? (are|is) (so )?(dumb|stupid|brain)|\bИИ\b|интеллект|нейросет|туп(ой|ые|ят|ость)|\bIA\b|inteligencia artificial|intelligence artificielle|\bSI\b|sztuczn|yapay zek|\bKI\b|人工智能|智障|인공지능|\bai\b",
"D4promises/alphas": r"\balphas?\b|\bbeta\b|\bdemo\b|promis|trailer|\bli(e|ed|es)\b|false advert|mislead|cut content|removed|альф|\bбет[аеу]|демк|демо|обещ|трейлер|обман|вырез|прометь|promet|promesa|alfa|obiec|vaat|söz ver|versproch|宣传|虚假|阉割|알파|베타|약속|体験版",
"D5story/ending": r"\bstory|ending|cliff.?hang|\blore\b|answers|plot\b|сюжет|концовк|финал|клиффх|historia|\bfinal\b|histoire|\bfin\b|fabuł|zakończen|hikaye|Story|\bEnde\b|剧情|结局|스토리|결말|엔딩",
"D6abandoned": r"abandon|\bdead\b|patch ?#?10|\bHN ?3\b|hello neighbou?r 3|savehn2|cancel|unfinished|incomplete|half.?baked|заброс|забил|10.?(й)? ?патч|патч ?10|третью часть|недоделан|сыр(ой|ая)|abandonad|abandonné|porzuc|niedokończ|terk|yarım|eingestellt|aufgegeben|unfertig|放弃|烂尾|半成品|버려|방치|미완성",
"D7boring/linear": r"bor(ing|ed)|repetiti|\bfetch|linear|tedious|скучн|однообраз|линейн|нудн|aburrid|repetitiv|lineal|ennuyeu|répétiti|linéaire|nudn|powtarzal|liniow|sıkıcı|tekrar|langweil|eintönig|无聊|重复|线性|지루|반복",
"D8dlc": r"\bdlcs?\b|add.?on|season pass|длс|дополнени|DLC",
"D9freedom/interact": r"freedom|sandbox|pick (up|things|objects|stuff)|\bthrow(ing)?\b|interact|stack(ing)? (boxes|things)|свобод|песочниц|взаимодейств|брать (предмет|вещи)|кидать|бросать|libertad|interactu|liberté|interagir|wolnoś|interakc|özgürlük|etkileşim|Freiheit|自由|互动|자유|상호작용",
"D10guidance": r"guide|\bhints?\b|tutorial|walkthrough|youtube|pixel.?hunt|unclear|confus|figure (it )?out|where to go|what to do|objective|подсказ|гайд|прохожден|непонятн|куда идти|что делать|ютуб|гу[іи]д|guía|pistas?\b|\bindices?\b|poradnik|wskazów|niejasn|rehber|ipucu|Anleitung|Hinweis|攻略|提示|공략|힌트",
"D11noconsequence": r"consequence|no (fear|tension|stakes)|not (at all )?(scary|creepy)|nothing at stake|no punishment|не страшн|нет страха|последстви|наказани|no da miedo|pas (peur|effrayant)|nie (jest )?straszn|korkutucu değil|korkmu|nicht (grusel|gruselig)|不恐怖|不吓人|没有后果|안 무서|무섭지",
"D12too easy": r"(too|very|so|super|way) easy|слишком (легк|лёгк|прост)|очень (легк|лёгк|прост)|muy fácil|demasiado fácil|trop facile|za łatw|zbyt łatw|çok kolay|zu (einfach|leicht)|太简单|너무 쉬",
"D14empty": r"empty|nothing (to do|in the)|lifeless|dead (town|world)|open.?world|пуст|открыт\w+ мир|vacío|mundo abierto|\bvide\b|monde ouvert|pust|otwart\w+ świat|boş|açık dünya|\bleer\b|offene Welt|空荡|开放世界|텅|오픈 ?월드",
"D15save/lost": r"save (slot|file|game|system)|\bsaves?\b|\bsaving\b|slot|lost (my |all )?(progress|item|key|everything)|disappear(ed)? (item|key|forever)|сохранен|сейв|прогресс|пропа(л|да)|исчез|guardad|partida|sauvegarde|zapis|kayıt|Speicher|存档|저장|セーブ",
"D16controls": r"control(s|ler)\b|inventory|key ?bind|remap|sensitivity|\bfov\b|motion blur|clunk|управлени|инвентар|раскладк|controles|inventario|contrôles|inventaire|sterowani|ekwipun|envanter|Steuerung|Inventar|操作|背包|조작|인벤토리",
"D17replay": r"replay|once you (beat|finish|complete)|after (beating|finishing|you beat|completing)|реиграбель|после прохождения|rejugab|rejouab|regrywal|tekrar oyna|Wiederspiel|重玩|다시 할|리플레이",
"D18switch": r"\bswitch\b|нинтендо|nintendo",
}
neg=[r for r in R if r["kind"]=="negative"]; pos=[r for r in R if r["kind"]=="positive"]
print("reviews:",len(pos),"positive",len(neg),"negative")
hits={}
for k,v in T.items():
    rx=re.compile(v,re.I)
    p=[r["n"] for r in pos if rx.search(r["text"])]; n=[r["n"] for r in neg if rx.search(r["text"])]
    hits[k]={"pos":p,"neg":n}
    print(f"{k:22s} pos {len(p):4d}  neg {len(n):4d}")
json.dump(hits,open("tmp/themes.json","w"))
