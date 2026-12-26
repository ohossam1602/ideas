import json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
rows = [json.loads(l) for l in open(r'D:\Omar Games\games\008-pc-building-simulator\_work\reviews\raw.jsonl', encoding='utf-8') if l.strip()]
rows = [r for r in rows if r.get('n') and (r.get('text') or '').strip()]
P = [r for r in rows if r['n'][0] == 'P']
N = [r for r in rows if r['n'][0] == 'N']
pats = {
 'repet': r'gets? old|nothing new|same few|千篇一律|一成不变|都一样|一样的|одно и то же|одно и тоже|mesm[oa]s? (coisa|tarefa)|lo mismo|immer (das )?gleiche|hep aynı|w kółko|똑같|同じ|repetit|repetiv|monoton|same (thing|job|task)|over and over|boring|bored|bore\b|单调|重复|无聊|枯燥|однообраз|скучн|надоед|приеда|repetitiv|entediante|chato|enjoat|aburrid|monóton|langweil|eintönig|sıkıc|tekrar|nudn|monotonn|powtarza|지루|반복|단조|飽き|単調|作業',
 'bugs': r'(?<![a-z])bug|glitch|crash|broken|stuck|freez|卡死|闪退|恶性|баг|вылет|глюк|зависа|erro[sr]?\b|trav|Fehler|abst[üu]rz|hata|donuyor|b[łl]ąd|b[łl]ęd|zawiesz|버그|오류|バグ|不具合',
 'oldparts': r'rtx ?[45]0|(?<![0-9])[45]0[6-9]0(?![0-9])|1[2-4](th|代)|2019|2020|2021|up.to.date|更新.{0,4}(硬件|配件)|(硬件|配件).{0,6}(更新|少|老)|old (parts|hardware|components|cards)|outdated|newer (parts|hardware|gpu|cpu|cards)|new (parts|hardware)|more (parts|hardware|components)|missing|lack of|配件.{0,6}(少|老|旧|过时|更新)|过时|老旧|没有.{0,8}(显卡|cpu|处理器|配件|硬件)|устаре|стар(ые|ых|ое) (комплектующ|желез|детал)|нет (новых|современн)|мало (комплектующ|деталей|желез)|desatualiz|pe[çc]as (antigas|novas|velhas)|faltam?|veraltet|neue (teile|hardware)|fehlen|eski (parça|donanım)|yeni parça|przestarza|brakuje|부족|옛날|古い|足りな',
 'simple': r'too (simple|easy)|no challenge|not (very )?realistic|unrealistic|simplif|shallow|casual|太简单|简单|不够真实|缺乏挑战|слишком прост|нереалист|неправдоподоб|simples demais|fácil demais|irreal|zu (einfach|leicht)|unrealist|çok (basit|kolay)|zbyt (prost|łatw)|za (prost|łatw)|단순|쉬워|簡単すぎ|単純',
 'epic': r'epic|эпик|에픽|エピック',
 'abandon': r'abandon|no (more )?updates|stopped updat|not updated|unsupport|dead game|弃坑|停更|不更新|停止更新|забро|не обновля|прекрати\w* обновл|abandonad|sem atualiz|keine updates|nicht mehr (gepflegt|aktualisiert)|güncellem\w* (yok|gelmiyor)|porzuc|brak aktualiz|업데이트가? ?(없|끊|안)|放置',
 'runs': r'很卡|太卡|卡的|卡得|\blag|fps|stutter|optimi[sz]|performance|choppy|jerk|overheat|fan(s)? (noise|loud)|卡顿|掉帧|优化|帧数|发热|лаг|фриз|оптимизац|тормоз|греет|otimiza|travando|engasg|rucke|ruckel|leistung|kasm|optimizasyon|przycina|klatek|최적화|렉|프레임|重い|カクカク',
 'interf': r'(?<![a-z])UI(?![a-z])|interface|inventory|(?<![a-z])menu|sort|filter|notes?\b|notepad|界面|库存|筛选|分类|便签|интерфейс|инвентар|заметк|блокнот|сортировк|фильтр|invent[áa]rio|anota[çc]|filtr|Benutzeroberfläche|Inventar|Notiz|sortier|arayüz|envanter|ekwipunek|notat|인벤토리|UI가|インベントリ|メモ',
 'price': r'price|expensive|overpriced|(?<![a-z])dlc|not worth|costs?\b|价格|太贵|贵|dlc|цен[аыу]\b|дорог|preço|caro|precio|teuer|Preis|pahalı|fiyat|cen[ay]\b|drog|비싸|가격|値段|高い',
 'rating': r'rating|stars?\b|review(s)? (from|by) customers|unfair|评分|差评|星级|оценк|звезд|зв[ёе]зд|avalia[çc]|estrelas|estrellas|Bewertung|Sterne|puan|y[ıi]ld[ıi]z|ocen[ay]|gwiazd|별점|평점|星',
 'slow': r'\bslow|tedious|takes? (too )?long|one by one|every screw|screw|慢|繁琐|麻烦|拧螺丝|долг|нудн|медленн|утомит|винт|lent[oa]|demora|parafus|cansativ|langsam|mühsam|schraub|yavaş|vida|wolno|powoli|żmudn|śrub|느리|느려|나사|遅い|ネジ|面倒',
 'money': r'debt|profit|budget|salary|pay(ment|s|ing)?\b|earn|bankrupt|money|赚|钱|预算|亏|债|долг|прибыл|бюджет|зарплат|деньг|d[íi]vida|lucro|or[çc]amento|Schulden|Gewinn|Budget|borç|para\b|bütçe|d[łl]ug|zysk|bud[żz]et|pieni[ąa]dz|빚|예산|돈|借金|予算',
 'crook': r'scam|crook|cheat|steal|swindl|奸商|偷|мошен|обман|барыг|golpe|trapace|estafa|betrug|abzock|dolandır|oszu|사기|용팔이|詐欺',
 '3dmark': r'3d ?mark|benchmark|跑分|跑个分|бенчмарк|3дмарк|벤치|ベンチ',
 'saves': r'\bsave(s|d| ?file| ?game)?\b|autosave|corrupt|lost (my )?(progress|save)|存档|сохранен|сейв|salvamento|jogo salvo|Speicherstand|kayıt|zapis|세이브|저장|セーブ',
 'lang': r'language|translat|english only|no (chinese|turkish|russian)|汉化|中文|翻译|语言|язык|перевод|русификац|idioma|tradu[çc]|Sprache|übersetz|türkçe|dil\b|t[łl]umacz|język|polsk|한글|한국어|번역|日本語|翻訳',
 'begin': r'tutorial|explain|don.?t know (how|what)|no idea|confus|beginner|新手|教程|看不懂|不知道怎么|обучени|туториал|непонятно|не объясн|tutorial|explica|iniciante|Anfänger|erklär|öğretici|başlangıç|samouczek|początkuj|튜토리얼|설명|チュートリアル|説明',
 'purpose': r'no (point|purpose|goal|end)|nothing to (do|buy|work)|endless|meaningless|没有意义|没意义|毫无意义|нет смысла|бессмысл|sem sentido|sem objetivo|sinnlos|kein(en)? (sinn|ziel)|anlamsız|bez sensu|의미가? ?없|目的がな',
}
for name, pat in pats.items():
    rx = re.compile(pat, re.I)
    p = sum(1 for r in P if rx.search(r['text']))
    n = sum(1 for r in N if rx.search(r['text']))
    print(f'{name:9s} N {n:4d}   P {p:4d}')
last = sorted(N, key=lambda r: str(r.get('date')))[-226:]
rx = re.compile(pats['oldparts'], re.I)
print('oldparts in last 226 N:', sum(1 for r in last if rx.search(r['text'])), 'first date of them', last[0].get('date'))
print('N 100h+:', sum(1 for r in P if (r.get('hours_total') or 0) >= 100), [k for k in P[0].keys()])
