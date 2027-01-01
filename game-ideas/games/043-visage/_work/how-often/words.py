LOST=[
 r"no (real |clear |fucking |goddamn |absolute )?(idea|clue) (on |of |about |as to )?(what|where|how)|(what|where)('?s)? (the (hell|fuck|heck) )?(i|you|u|we)('re|'m| are| am)? ?(even |actually )?(supposed|meant|need|have|had|should|are|were) ?(to )?(do|go)|what to do|where to go|what (i|you) (was|were|am|are) doing|how to (progress|proceed|advance|continue)|(wander|walk|run|stumbl|roam)\w* (around )?(aimless|blind|in circles|around)|aimless|in circles",
 r"不知道|不晓得|不懂|迷茫|没(有)?(任何|什么|一点|太多|明确)?(的)?(引导|指引|提示|目标|线索)|(引导|指引|提示|线索|目标).{0,6}(少|缺|差|不足|不够|不明|模糊|没有|烂|极|弱)|攻略|一头雾水|无头苍蝇|乱逛|瞎逛|瞎转|莫名其妙|卡关|谜语|引导|指引|提示|线索|谜题|解谜|解密",
 r"что (мне |тебе |вам |от (тебя|меня|вас) |нужно |надо )*(делать|хотят|требу)|куда (идти|мне|надо|бежать)|гайд|прохождени|непонятн|не понятн|не понима|подсказ|блужда|бродить|бродишь|бесцельн|не знаешь|не объясн|не ясно|неочевидн|загадк|головолом|методом тыка|логик",
 r"keine ahnung|was (man|ich|du|zu) (\w+ ){0,3}(tun|machen|soll|muss)|wohin|ziellos|planlos|lösung|walkthrough|hinweis|herumirr|irrt|orientierung|weiß nicht|weiss nicht|rätsel|anhaltspunkt|komplettlösung|kein(en)? plan",
 r"공략|힌트|뭘 ?해야|무엇을 ?해야|뭘 ?하|어떻게 ?(해|하)|어디로|헤매|헤메|불친절|단서|퍼즐|모르|가이드|길찾|진행",
 r"攻略|ヒント|何を(すれ|し)|どこ|迷|わから|分から|不親切|誘導|謎|ノーヒント|手探り",
 r"ne yapaca|ne yapman|ne yapmam|nereye|rehber|ipucu|yönlendir|bulmaca|anlamsız|amaç|çözüm|walkthr|youtube|video(ya|dan|lar)",
 r"quoi faire|que faire|où aller|soluce|solution|indice|aucune indication|perdu|énigme|errer|tourner? en rond|au hasard|comprendre",
 r"qu[eé] (hacer|tienes|debes|hay que)|guía|guia|pista|d[oó]nde|perdid|acertijo|puzle|o que fazer|dica|onde ir|enigma|sin rumbo|sem rumo|aleatori",
 r"poradnik|co (mam |masz |trzeba )?(robić|zrobić)|wskaz|gdzie|zagad|nie wiadomo|nie wiem|błądz|cosa fare|indizi|dove andare|guida|enigm|що робити|підказ|незрозуміл|куди|mit kell|segítség|co dělat|návod|nápov|vad man|mitä",
 r"walk-?through|\bguide|look(ed|ing)? (it |things |stuff |everything |shit )?up|cryptic|obtuse|obscure|no (direction|guidance|hint|instruction|explanation|indication|objective|tutorial|clear)|lack of (direction|guidance|hint|instruction|explanation|clarity)|(zero|little|any|without|some|more|bad|poor|better|clear) (direction|guidance|hints?|instruction|explanation|indication|objective|hand ?holding)|nonsens\w*|illogical|trial and error|vague|unintuitive|figur\w+ (it |things |stuff )?out|stuck|confus\w*|guess\w*|lost\b|unclear|convoluted|arbitrary|youtube|google|direction|hints?\b|puzzl\w*|objective|clue|progress\w*"]
CTRL=[
 r"(inventory|control|interact\w*|movement|mechanic|\bUI|interface|handling|doors?|items? management|item system)s?\b.{0,40}(clunk|awkward|terribl|awful|horribl|bad\b|worst|annoy|frustrat|shit|clumsy|unintuitive|trash|garbage|poor|janky|stiff|suck|pain|weird|confus|cumbersome|convoluted|ass\b|tedious|stupid|mess)|(clunk|awkward|terribl|awful|horribl|bad|worst|annoy|frustrat|shit|clumsy|unintuitive|trash|garbage|poor|janky|stiff|weird|confus|cumbersome|convoluted|tedious|stupid|horrid|atrocious)\w*.{0,30}(inventory|controls?|interact\w*|mechanics|\bUI\b|interface|handling|doors|item)",
 r"操作|手感|物品栏|背包|按键|键位|交互|开门|道具栏|拿东西|手柄|鼠标|右键|左键",
 r"управлени|инвентар|интерфейс|взаимодейств|двер|кнопк|мышк|предмет|геймпад",
 r"steuerung|inventar|türen|bedienung|maus|taste|interaktion|controller|handhabung",
 r"조작|인벤|키 ?설정|상호작용|문 ?(을 )?(여|열)|마우스|아이템|컨트롤",
 r"操作|インベントリ|ドア|ボタン|マウス|キーボード",
 r"kontrol|envanter|arayüz|mekanik|kapı|eşya|tuş",
 r"contr[oô]le|inventaire|maniabilit|jouabilit|\bportes?\b|touches?\b|ergonomi|souris|objets",
 r"control(es)?\b|inventari|invent[aá]rio|manej|\bpuertas?\b|\bportas?\b|mec[aá]nic|botón|botão|interfa[cz]|interac|interaç|comandi|jugabilidad|jogabilidade",
 r"sterowani|ekwipun|drzwi|przycisk|керуванн|інвентар|irányít|ovládán|inventář|kontroll",
 r"\binventory|\bcontrols?\b|control scheme|\bcontroller|\binterface|\bmechanics?\b|key ?bind\w*|\bbuttons?\b|\bmouse\b|\bclunk\w*|\bjanky?\b|\binteract\w*|\b(pick|picking|drop|dropp\w+|equip\w*|hold(ing)?) (up |down |the |an |a |your |my |it|item|stuff)|\bhands\b|(open|clos)\w* (the |a )?(door|drawer)"]
BORE=[
 r"\bbor(ed|ing|edom|e)\b|snooz\w*|yawn\w*|dull|tedious|tedium|monoton\w*",
 r"无聊|乏味|枯燥|不吓人|不恐怖|不可怕|没(有)?(那么|什么|多|太|啥)?(恐怖|吓人|可怕)|不害怕|不怎么(恐怖|吓)|无趣|困|睡着|催眠|疲劳|疲惫|厌|烦|麻木|冗长|拖沓",
 r"скуч|скук|нудн|не (\w+ )?(страшн|пугает|пуга)|уныл|зева|утомл|надоеда|усып|однообраз|монотон|затянут|душн",
 r"langweil|\böde\w*|nicht (\w+ )?(gruselig|angst|grusel|horror)|eintönig|ermüd|einschlaf|zäh\b",
 r"지루|재미없|재미 ?(가|는)? ?없|안 ?무섭|무섭지|노잼|졸리|루즈|피곤",
 r"退屈|つまら|怖く(は)?な|飽き|眠|面白く(は)?な|だれ|ダレ|苦痛|疲",
 r"sıkıc|sıkıl|sıktı|korkunç değil|korkutmuyor|korkutucu değil|bay(dı|ıyor)|uyku",
 r"ennuy|chiant|pas (peur|effrayant|flippant|flipper)|lassant|ennui|\bmou\b",
 r"aburri|no (da|dan|me dio|dio|asusta|causa|es) (\w+ )?(miedo|terror|asust|susto)|no asusta|no da miedo|ted[ií]o|chato|ent[eé]dia|não (dá|da|me deu|causa|assusta) ?(medo|susto)?|cansativ|mon[oó]ton|noios",
 r"nud(n|z)|nie stras|przynudn|nezaj|нудн|не страш|unalm|tylsä|tråkig|βαρετ",
 r"(not|n't|nt|never|less|barely|hardly|far from|zero|no longer|nothing|lack\w*|without|no)\b[^.!?]{0,28}\b(scar(y|ed|e|ing)|fear|terrif\w*|creep\w*|fright\w*|horror|spook\w*|tension|suspense|atmosph\w*)|(scar(y|ed|es?)|fear|terror|horror|tension|suspense|immersion)\b.{0,45}(gone|wears|wore|disappear\w*|lost|fades?|vanish\w*|stops?|stopped|dies|killed|ruin\w*|evaporat\w*|away|dissipat\w*|old\b|annoy\w*|frustrat\w*)|(stops?|stopped|kills?|ruins?|killed|ruined|lose|loses|lost) (being |the |all |any |its )*(scar\w+|fear|horror|tension|suspense|atmosphere|immersion)|\blame\b|uninterest\w*|not fun|no fun|unfun|waste of time|slog|repetit\w*|not interesting|chore|drag(s|ged)?\b|fell asleep|asleep|sleep|nothing happen\w*|walking sim\w*"]
BUG=[
 r"\bbugg?(s|y|ed|ing|gy)?\b|glitch\w*|crash\w*|corrupt\w*|soft-?lock\w*|(game|progress|story)[- ]?break\w*|unplayable",
 r"bug|BUG|崩溃|闪退|卡死|死机|存档|坏档|报错|黑屏|卡住|卡图|穿模|丢失|恶性|优化",
 r"баг|вылет|краш|сохранени|завис|сломал|лаг(ает|и)|сейв|глюч|не запуска|оптимиз",
 r"absturz|abgestürzt|stürzt|fehler|speicher|spielstand|verbuggt|hängt|funktioniert nicht|ladebildschirm",
 r"버그|튕|렉|세이브|저장|오류|멈|크래시|최적화|로딩",
 r"バグ|落ち|クラッシュ|セーブ|フリーズ|エラー|不具合|進行不能|ロード",
 r"çök|hata|kayıt|donma|donuyor|takıl|açılm|kaydet|optimiz",
 r"plant(e|age|é)|sauvegarde|freeze|bogue|corromp",
 r"cierra|cuelga|guardad|partida|congel|trava|fechou|salvament|\bsave|corromp|optimiza|otimiza|error|erro\b",
 r"błęd|zapis|zawies|вилітає|збереж|fagy|hiba|mentés|uložen|pád|blocca|salvatagg",
 r"fr(ee|o)ze\w*|freezing|broken|\bsav(e|es|ed|ing)\b|black screen|load(ing)? screen|won'?t (start|launch|load|run|open)|(doesn|didn|does|did|don)'?t? (not )?(work|load|trigger|launch|start|spawn)|stutter\w*|\bfps\b|frame ?rate|perform\w*|optimi[sz]\w*|\blag\w*|textures?|stuck (in|on|inside|behind|at)|disappear\w*|despawn\w*|restart\w*|fell through|error|support\b|fatal"]
DEATH=[
 r"(random|unfair|cheap|sudden|instant(ly)?|insta|arbitrary|unavoidable|inevitable|constant|pointless)\w*[- ]?(\w+ )?(death|die|dying|kill|dead)\w*|(death|die|dying|kill\w*|dead)\b.{0,30}(random|unfair|cheap|sudden|instant|no reason|no warning|out of nowhere|nothing you can|without|bullshit|over and over|again and again|repeated\w*)|one[- ]?shot\w*|\binsta([- ]?(kill|death|fail|dead)\w*)?\b|instant[- ]?(kill|death)\w*",
 r"死亡|暴毙|秒杀|杀死|被杀|必死|去世|死了|死掉|即死|猝死|死",
 r"умира|умер|смерт|убива|убил|погиба|сдох|дохн",
 r"sterben|stirbt|tod\b|tode|getötet|tötet|gestorben|stirbst|\btot\b",
 r"죽|즉사|사망",
 r"死|殺|即死|ゲームオーバー",
 r"öl(üm|dür|üyor|dü|mek|üp)",
 r"mour(ir|t|ez)|\bmort|tue\b|tuer|meurs|meurt",
 r"muer(t|o|e)|morir|mata|morr(e|i)|morte|matou",
 r"umier|śmier|zgin|zabi|помира|вбива|смерт|meghal|halál|smrt|umř|muor",
 r"\b(die|dies|died|dying|death|deaths|dead|kill\w*|game over)\b"]
SLOW=[
 r"(walk\w*|mov(e|es|ing|ement)|run(ning|s)?|sprint\w*|speed|pace|pacing|character)\b.{0,35}(slow\w*|snail|glacial|sluggish|crawl)|(slow\w*|snail\w*|glacial|sluggish)\b.{0,35}(walk\w*|mov\w*|run\w*|sprint|speed|pace|pacing|character|anim\w*)|backtrack\w*|(walk|run|sprint)\w* speed|\bsprint\b",
 r"走路|跑步|移动速度|太慢|很慢|慢|缓慢|龟速|来回跑|跑图|跑来跑去|拖沓|冗长|节奏",
 r"медленн|скорост|черепаш|ползет|ползёт|беготн|затянут|долг|тягуч|бег\b",
 r"langsam|geschwindigkeit|zäh|schnecke|laufen|rennen|lauferei|sprint",
 r"느리|느려|속도|걸음|달리|뛰",
 r"遅|歩く|歩き|走|移動|テンポ|長い",
 r"yavaş|yürü|koş|hız",
 r"\blente?(ment|ur)?\b|vitesse|courir|aller[- ]retour|longueur",
 r"\blent[oa]s?\b|camina|velocidad|velocidade|correr|andar\b|devagar",
 r"woln|powoln|повільн|lassú|pomal|chodz|lungh",
 r"\bslow\w*|un-?skipp?able|(can'?t|cannot|no) (even )?skip|skip (the )?(death|cut|anim)\w*|\bdrag(s|ged|ging)? (on|out|\w+ along)\b|takes? (too long|forever|ages|so long|long)|too long|(cutscene|animation|scene)s?\b.{0,30}(long|slow|again|time|every)|(long|slow|same)\b.{0,25}(death|load|animation|cutscene|scene|walk|corridor|hall)\w*|load(ing)? (time|screen)s?"]
STORY=[
 r"\b(story|plot|ending|endings|narrative|lore|storyline|storytelling|conclusion)\b",
 r"剧情|故事|结局|叙事|谜语人",
 r"сюжет|истори|концовк|лор\b|повествован",
 r"story|geschichte|handlung|\bende\b|erzähl",
 r"스토리|결말|엔딩|줄거리|이야기",
 r"ストーリー|話|エンディング|結末|物語|シナリオ",
 r"hikaye|hikâye|senaryo|son(u|unda)\b|konu",
 r"histoire|scénario|\bfin\b|récit|scenario",
 r"historia|história|final|trama|enredo|argumento|narrativ",
 r"fabuł|histori|zakończ|сюжет|історі|кінців|történet|příběh|storia|finale"]
DARK=[
 r"(too|so|pitch|very|extremely|overly|stupidly|really|ridiculously|super|damn|insanely) (dark|black)|dark(ness)?\b|brightness|gamma|can'?t see|cannot see|couldn'?t see|visib\w*|flash(es|ing|y)?\b|flicker\w*|headache\w*|nause\w*|motion ?sick\w*|sick\b|eyes?\b|epilep\w*|strob\w*|dizz\w*|field of view|\bfov\b|subtitle\w*",
 r"太黑|太暗|很黑|黑|暗|看不清|看不见|看不到|亮度|晕|头疼|头痛|眼睛|瞎|闪|恶心",
 r"темн|темно|ничего не видно|не видно|яркост|глаз|голов(а|ная|е)|тошн|укачив|мерца|вспышк|мига",
 r"dunkel|helligkeit|kopfschmerz|übel|augen|blitz|flacker|sieht nichts|sehen",
 r"어두|어둡|안 ?보|멀미|눈|밝기|깜빡|두통|깜깜",
 r"暗|見え|明る|酔|頭痛|目が|点滅|フラッシュ",
 r"karanlık|göz|baş(ım|ı)? ?(ağrı|dön)|mide|parlaklık|görün",
 r"sombre|noir\b|luminosit|yeux|nausée|mal de|\bvoit|flash",
 r"oscur|escur|mareo|ojos|olhos|dor de cabeça|brillo|brilho|enjoo|no se ve|parpade|piscan",
 r"ciemn|oczy|темно|очі|sötét|szem|tma|oči|buio|occhi"]
SAN=[
 r"sanity|\bbulbs?\b|lighters?\b|candles?\b|\bpills?\b|light ?bulbs?|light switch\w*|(turn|switch)\w* (the |on |off |all |every )*(the )?lights?|lights? (on|off|go|out|source)\w*|matches|resource\w*|supplies",
 r"理智|精神值|san值|san|SAN|灯泡|打火机|蜡烛|药|开灯|关灯|灯",
 r"рассуд|лампоч|зажигалк|свеч|таблет|свет\b|света|психик|спичк",
 r"verstand|glühbirn|feuerzeug|kerze|pille|tablette|licht",
 r"정신력|전구|라이터|양초|촛불|약\b|불을|불 ?(켜|끄|꺼)|조명|이성",
 r"正気|電球|ライター|ロウソク|ろうそく|蝋燭|薬|SAN|電気|ランプ|明かり",
 r"akıl|ampul|çakmak|mum|hap\b|ilaç|ışık|ışığ",
 r"santé mentale|ampoule|briquet|bougie|pilule|lumière|cachet",
 r"cordura|sanidad|sanidade|bombill|lâmpada|encendedor|mechero|isqueiro|vela|pastilla|p[ií]lula|luz|luces|luzes",
 r"poczytaln|żarów|zapalnicz|świec|tablet|światł|глузд|ламп|світл|запальнич|gyertya|öngyújt|žárov|svíčk|luce|luci"]
T={'n-lost':('N',LOST),'n-ctrl':('N',CTRL),'n-bore':('N',BORE),'n-bug':('N',BUG),'n-death':('N',DEATH),'n-slow':('N',SLOW),'n-story':('N',STORY),'n-dark':('N',DARK),'n-san':('N',SAN),
'p-lost':('P',LOST),'p-ctrl':('P',CTRL),'p-bug':('P',BUG)}
REPEAT=[
 r"repetit\w*|repeat\w*|over and over|again and again|the same (thing|trick|scare|event|jump|few|stuff|sound|old|three|shit)|(tenth|\d+th|hundredth|thousandth) time|every (time|few (seconds|minutes)|\d+ seconds|two seconds|five seconds)|wears? off|wore off|got old|gets old|desensiti\w*|predictab\w*|get used to|got used to|same scares?|recycl\w*|spam\w*",
 r"重复|反复|一样的|同样的|老是|总是|每次|习惯了|麻木|套路",
 r"повтор|однообраз|одно и то же|одни и те же|одно и тоже|кажд(ый|ые|ую) (раз|\d+)|постоянно|предсказ|приедает",
 r"wiederhol|immer (wieder|gleich|das gleiche|dasselbe)|ständig|repetitiv|abgenutzt|vorhersehbar|zum (x|\d+)",
 r"반복|계속|똑같|매번|패턴|익숙|예상 가능",
 r"同じ|繰り返|何度も|毎回|慣れ|ワンパターン|マンネリ",
 r"sürekli|tekrar|aynı|hep\b",
 r"répétiti|répèt|encore et encore|toujours (la|le|les) même|sans cesse|à chaque fois|redondan",
 r"repetitiv|repetiti|repite|repetem|siempre|sempre|otra vez|constantemente|toda hora|previsible|previsível",
 r"powtarz|w kółko|przewidywaln|повторю|постійно|ripetitiv|ismétl|opakuj"]
PAUSE=[r"\bpaus\w*|\bESC(ape)?\b( key| menu)?|暂停|时停|пауз|일시정지|ポーズ|一時停止|duraklat|\bdurdur|пауз|pauz"]
SECOND=[r"(second|third|3rd|last|final|later|fourth|4th|2nd|remaining|other) (half|chapters?|part|act|hours|section)|(chapter|chapitre|kapitel|cap[ií]tulo|챕터|глав\w*|チャプター) ?(3|4|three|four|iii|iv|III)|rakan|ракан|拉坎|瑞肯|라칸|ラカン|hospital|больниц|医院|병원|病院|krankenhaus|hôpital|tapes?\b|vhs|cassette|кассет|录像带|磁带|비디오|테이프|第(三|四|3|4)章|후반|后期|后面|最后|dwayne|德维恩|последн\w+ (глав|част)|letzte\w* (kapitel|teil)|drittes? kapitel|son bölüm|último cap"]
VR=[r"\bVR\b|virtual reality|виртуальн|abandon\w*|promis\w*|no updates?|(not|never|hasn'?t|haven'?t|don'?t|zero|no|any|without|last|long|slow|lack of|few|more) (\w+ ){0,3}(updates?|communicat\w*|news|patch\w*|fix\w*|support)|radio silen\w*|silence|kickstarter|backer|refuse to (patch|fix)|更新|弃坑|跳票|承诺|画饼|不修|обновлен|заброс|обеща|забили|update|aufgegeben|versproch|업데이트|버려|약속|アップデート|更新|güncelle|mise à jour|abandonn|promes|actualiz|abandonad|atualiz|оновлен"]
BODY=[r"no (arms|hands|body|legs|feet)|without (arms|hands|a body)|float\w*|telekine\w*|invisible (hands|arms|body)|(faces?|characters?|models?|humans?|npcs?|people)\b.{0,40}(ugly|bad\b|ps[1-3]|plastic|stiff|uncanny|laugh\w*|funny|silly|dated|janky|poor|wax|doll|cheap|goofy|awful|dead|weird)|(ugly|bad|stiff|silly|goofy|awful|janky|outdated|poor|dead|laughable|ridiculous) .{0,20}(faces?|character models?|models|human\w*|animations?|npcs?)|没有手|没有身体|人物(建模|模型)|建模|无手|空气人|без рук|нет рук|рук(и)? (не|нет)|телекинез|летают|парят|модел|анимаци|partes? del cuerpo|sin manos|no tiene manos|no tiene cuerpo|pas de (mains|corps|bras)|flott|schweb|keine (hände|arme)|gesicht|손이 없|몸이 없|手がない|腕がない|体がない|浮|telepat|telekin|telecin|levita|sem mãos|caméra volante|disembodied"]
BORROW=[r"cliche\w*|clich[ée]\w*|rip-?off\w*|copy|copied|copying|copies|cop(ia|iado|ião)|generic|unoriginal|original\b|derivative|stole\w*|steal\w*|seen (it |this |that )?before|clone\w*|knock-?off|wannabe|off-brand|borrow\w*|trope\w*|inspired|inspiration|layers of fear|silent hill 4|the room|抄|模仿|山寨|缝合|老套|俗套|套路|借鉴|原创|照搬|клише|штамп|копи|украл|содрал|вторич|плагиат|пароди|klischee|kopie|abgekupfer|geklaut|클리셰|베낀|베꼈|짜깁기|따라|パクリ|ありがち|二番煎じ|オマージュ|klişe|kopya|çalıntı|taklit|plagi|pompé|refrito|klisze|штамп|banal"]
T.update({'n-repeat':('N',REPEAT),'n-pause':('N',PAUSE),'p-pause':('P',PAUSE),'n-second':('N',SECOND),'p-second':('P',SECOND),'n-vr':('N',VR),'n-body':('N',BODY),'p-body':('P',BODY),'n-borrow':('N',BORROW),'p-borrow':('P',BORROW)})
DREAD=[
 r"atmosph\w*|athmosph\w*|atmoshp\w*|ambian\w*|ambien(t|te|ce|tação|tación|taci|taz)\w*|tension|suspens\w*|\bdread\w*|immers\w*|uneas\w*|unsettl\w*|eer(ie|y)\w*|creepy|on edge|anxi\w*|\btense\b|\bvibes?\b|stress\w*|paranoi\w*|oppress\w*|mood\b",
 r"氛围|气氛|气愤|紧张|压抑|压迫|沉浸|代入|氣氛|诡异|心理恐怖|精神|窒息",
 r"атмосф|напряж|погружен|саспенс|гнетущ|жутк|тревог|давит|давящ|напряг|параной",
 r"atmosph|stimmung|spannung|spannend|beklemm|anspann|immersi|bedrück|unheimlich|nervenkitzel",
 r"분위기|긴장|몰입|압박|쫄깃|불안",
 r"雰囲気|緊張|没入|空気感|不気味|世界観|プレッシャー",
 r"atmosfer|gerilim|gergin|geril|ortam",
 r"atmosf|ambiance|tension|angoiss|immersi|stress|oppress|tensión|tenso|tensa|inmersi|imersi|angust|suspense|agobi|nervio",
 r"klimat|napięci|напруг|занурен|hangulat|feszült|tensione|ansia"]
FRIGHT=[
 r"(scar(y|iest|ed|es|ing)|terrif\w*|horrif\w*|fright\w*|creep\w*|spook\w*|nightmar\w*|heart ?attack|cardiac|pants|pissed|shit(ting|s)? (my|your|me|out|bricks)|shat|poop\w*|crap\w*|pee\w*|fear\w*|terror\w*|jump(ed|ing)|scream\w*|disturb\w*|trauma\w*|underwear|diaper\w*|chills?\b|goosebump\w*|haunt\w*|sleep\w*)",
 r"吓|恐怖|害怕|可怕|怕|尿|噩梦|心脏|惊悚|瑟瑟|阴间|嚇|魂|胆|惊|尖叫|san",
 r"страш|пуга|испуг|ужас|кирпич|жутк|обосра|сердц|инфаркт|кошмар|очко|штан|крич|сран|ссыт|боя|хоррор|скример",
 r"grusel|angst|horror|schreck|schock|albtraum|alptraum|herzinfarkt|hose|erschreck|furcht|schiss",
 r"무서|무섭|공포|쫄|지리|지렸|놀라|심장|소름|악몽|기절|무서",
 r"怖|ホラー|恐|ビビ|びびり|心臓|悲鳴|トラウマ",
 r"kork|altıma|altına|sıç|ürk|kabus|çığlık|ödü",
 r"peur|flipp|effray|terrif|horreur|cauchemar|chier|sursaut|frayeur|trouill|pipi",
 r"mied|terror|asust|susto|cag|pesadill|aterr|medo|assust|pesadel|infart|cora[zç]|horror|grit|tembl|borr",
 r"stras|przera|bałem|boję|horror|страш|ляка|лячн|жах|félelm|ijeszt|para|félt|hororo|bát|děs|strašid|paura|spavent|terror|uhygg|eng\b|น่ากลัว|หลอน"]

T.update({'p-dread':('P',DREAD),'p-fright':('P',FRIGHT)})
EARLYWAIT=[r"months?|years?|\bwait\w*|content|unfinished|incomplete|not (yet )?(finished|complete)|abandon\w*|dead game|release\w*|developers?|devs\b|更新|等|半年|ждать|ждал|месяц|разраб|entwickler|monat|jahr|개발|업데이트|開発|meses|año|desarrollador|desenvolvedor|développeu|mois|yıl|geliştirici"]
T['n-wait']=('N',EARLYWAIT)
FR2=[
 r"scariest|most (terrify|horrify|fright|scary|disturb|intense)\w*|(first|only) (horror )?game (that|to) (\w+ ){0,4}(scar|terrif|fright)\w*",
 r"terrify\w*|horrifying\w*|terrified|(so|very|really|too|actually|genuinely|truly|legit\w*|fucking|super|extremely|pretty|seriously|damn|still|quite|hella|always|absolutely|scary|legitimately) (fucking )?(scar(y|ed)|creepy|fright\w*|spooky)|scar(y|ed) (as|af|sh|the|me)\b|scares? (me|the|you)|scared|(sh[i*]t|shat|piss\w*|poop\w*|pee\w*|crap\w*) (my|your|me|out|his|her|a|an|our)|pants|underwear|diaper\w*|heart ?attacks?|nightmare\w*|(can'?t|couldn'?t|could not|cannot|unable to) (sleep|finish|continue|play)|goosebump\w*|chills|scream\w*|traumati\w*|frighten\w*|fear\b",
 r"\bscary\b|creepy|creepiest|(?<!jump)(?<!jump )(?<!jump-)\bscares?\b|spook\w*|horrif\w*|nerve|heart|brave|faint",
 r"最恐怖|最吓人|最可怕|吓(得|到|死|尿|人|坏|我|哭|的|一)|好(恐怖|可怕|吓)|很(恐怖|可怕|吓)|太(恐怖|可怕|吓)|(真|非常|确实|挺|十分|相当|特别|巨|更|极其|超|够)(的)?(是)?(很|挺|好|太|特别)?(恐怖|可怕|吓人|害怕)|害怕|尿|心脏|不敢|恐怖(性|感|度|程度)|怕|恐怖(?!游|类|氛|气|作|题|迷|解|元|风)",
 r"(сам|очень|реально|действительно|так|безумно|дико|чертовски|по-настоящему|правда)\w* (\w+ )?(страшн|жутк|пуга)|страшн|пуга\w+|испуг|обосра|обоср|кирпич|штан|инфаркт|боюсь|боял|боят|страх|ссыт|ссал|кричал|крик",
 r"grusel|angst|erschreck|erschrock|herz|hose|furcht|schrei|schiss",
 r"무서|무섭|쫄|지리|지렸|놀라|놀랐|심장|소름|쌀뻔|오줌",
 r"怖(い|く|か|す|さ|が)|恐怖(を|感|と)|ビビ|心臓|悲鳴|泣",
 r"kork(tu|ut|uy|tum|an)|en kork|altıma|altına|sıç|ürk|ödü",
 r"peur|flipp|effray|terrifi|cauchemar|chier|sursaut|frayeur|trouill|angoiss",
 r"\bmied|aterr|asust|susto|cag(a|u|ue|o)|pañal|medo\b|assust|pesad|infart|cardiac|terror[ií]fic|fralda|cueca|cagu|me garqu|gritar|grito",
 r"stras|przera|boję|страш|ляка|félelm|fél\b|děs|strašid|paura|cagare|spavent|น่ากลัว|uhygg|dårligt"]
T['p-fr2']=('P',FR2)
HOUSE=[
 r"graphic\w*|visual\w*|photo-?reali\w*|realis\w*|reali(ty|stic)|textures?|beautiful|gorgeous|stunning|(house|home|mansion|environment\w*|level|world|set) (design|is|feels|looks|itself|layout)|detail\w*|art(work| direction| style)|lighting|unreal|looks (amazing|great|incredible|good)",
 r"画面|画质|画風|画风|建模|场景|房子|房间|细节|真实|真實|写实|美术|地图|光影|室内|贴图",
 r"график|графон|визуал|реалист|картинк|красив|детал|дом(а|е|у)?\b|локац|проработ",
 r"grafik|grafisch|optik|realist|haus|detail|umgebung|aussehen|schön|unreal",
 r"그래픽|현실|디테일|집|저택|배경|비주얼",
 r"グラ|リアル|家|屋敷|映像|美し|綺麗|背景",
 r"grafik|gerçekçi|ev(in|de|i)?\b|detay|görsel|mekan",
 r"graphi|visuel|réalis|maison|décor|détail|beau|magnifique",
 r"gr[aá]fic|visual|realis|casa|detal|escenari|cenári|apartado|bonit|precios|hermos|lind|belo|foto",
 r"grafi|графік|візуал|будин|детал|dom(u|em)?\b|wygląd|gyönyörű|látvány|realism|dettagl|น่า|ภาพ"]
STORYP=STORY
RIDDLE=[
 r"puzzl\w*|riddl\w*|enigma\w*|hand-?hold\w*|hold(s|ing)? your hand|figur\w+ (it |things |everything |stuff )?out|brain\w*|think\w* (hard|outside)|clues?|challeng\w*",
 r"解谜|解密|谜题|谜|烧脑|动脑|探索|挑战|硬核",
 r"загадк|головолом|ребус|пазл|думать|мозг|логи|сложн",
 r"rätsel|knobel|puzzle|herausforder|denken",r"퍼즐|추리|단서|머리",r"謎|パズル|探索|ヒント",r"bulmaca|puzzle|zeka|beyin|kafa",
 r"énigm|puzzle|casse|réfléchi|cerveau|difficil",
 r"puzz?le|acertijo|enigma|quebra|desafi|pensar|cabeza|cabeça|dificult|rompecabezas|exploraci",r"zagad|загадк|головолом|fejtör|rejtvény|puzzle|enigm|hádan|logi"]
CHAP=[r"(each|every|all|three|four|3|4|different|both|other) (\w+ ){0,2}(chapters?|stor(y|ies)|characters?|ghosts?|episodes?)|chapters?\b.{0,50}(differ\w*|unique|own|vari\w*|distinct|style|feel|favou?rite|best)|(differ\w*|unique|own|vari\w*|distinct)\b.{0,40}chapters?|variety|varied|diverse",
 r"(每|各|三|四|几)(个|大)?(不同的)?(章|篇|人物)|章节.{0,20}(不同|各|风格|独特)|(不同|各).{0,10}章节|风格|多样",
 r"кажд\w+ (глав|истори|персонаж)|глав\w* .{0,40}(разн|отлич|свой|свою|своя|уникал)|разнообраз|разны\w+ (глав|истори)",
 r"(jedes|jeder|alle|drei|vier|verschied\w*) (kapitel|geschicht|story)|abwechsl|vielf",
 r"챕터(마다|별|들)|각 ?챕터|다양",r"章ごと|それぞれ|各章|バリエーション",r"her (bölüm|hikaye|karakter)|farklı",
 r"chaque (chapitre|histoire|personnage)|différent|vari[ée]",
 r"(cada|todos los|las|los|tres|3|4|distint\w*|diferente\w*) (cap[ií]tulo|historia|hist[oó]ria|personaje|fantasma)|variad|diferent|distint|divers",
 r"każd\w+ (rozdz|histor)|różn|кожн|різн|ogni (capitolo|storia)|divers[io]|minden fejezet|különböz"]
JOKE=[r"humou?r\w*|funny|hilarious|comed\w*|jokes?\b|laugh\w*|easter ?eggs?|secrets?\b|hot (chocolate|cocoa)|cocoa|coco\b|alien\b|shotgun|disco|danc\w*|neighbou?r\w*|kitchen|matr\w*ka|302|goofy|silly",
 r"彩蛋|搞笑|幽默|笑|跳舞|可可|巧克力|外星|厨房|302|蹦迪|迪斯科",r"пасхал|юмор|смешн|ржал|шутк|смея|танц|какао|инопланет|дробовик|секрет",
 r"easter|humor|lustig|lach|witz|geheim",r"이스터|웃|개그|춤",r"笑|イースター|小ネタ|ダンス|ココア|ユーモア",r"easter|komik|güld|espri|dans",
 r"humour|drôle|easter|rire|rigol|secret|clin d",r"humor|risa|gracios|easter|re[ií]r|divertid|secret|bail|engraçad|referenc|dan[cç]a|chiste|piada",r"humor|śmie|easter|пасхал|гумор|смішн|easter|ridere|nevet"]
FRIEND=[r"friends?\b|wife|husband|girlfriend|boyfriend|brother|sister|roommate|partner|discord|buddy|buddies|together|cousin|mates?\b|fianc\w*|family\b|with (someone|somebody|others|a group)|bestie|stream\w*",
 r"朋友|基友|室友|女朋友|老婆|男朋友|一起|伙伴|同学|对象|直播|搭子|兄弟|哥们|姐妹|多人|联机",r"друз|друг(ом|а|у|и|е|ой|ую)?\b|жен(ой|а|е)|девушк|парн|вместе|компани|брат|сестр|вдво|втро",
 r"freund|frau|kumpel|zusammen|zu (zweit|dritt|viert)|bruder|schwester|stream",r"친구|같이|여자친구|남자친구|형|동생|와이프|방송",r"友|一緒|妻|嫁|彼女|配信|みんな",r"arkada|birlikte|beraber|eşim|kardeş|sevgili",
 r"\bamis?\b|copain|copine|femme|ensemble|pote|à (deux|plusieurs)|frère|soeur",r"amig|novi[ao]|espos|herman|juntos|compañ|pareja|namorad|irmã|acompañ",r"znajom|przyjaci|dziewczyn|друз|разом|amic|barát|kamar|přítel"]
T.update({'p-house':('P',HOUSE),'p-story':('P',STORY),'p-riddle':('P',RIDDLE),'p-chap':('P',CHAP),'p-joke':('P',JOKE),'p-friend':('P',FRIEND)})
HOUSE2=[r"(graphic|visual|image|render|texture|lighting|environment|level design|house|home|mansion|detail|art|design|realis|reali|look|scenery|aesthetic|animation|model)\w*\b.{0,30}(amaz|great|good|nice|excellent|beaut|stun|gorg|fantas|incred|superb|top|perfect|solid|impress|crisp|best|insane|awesome|well|wonder|phenom|brillian|10|9|detail|realis|love|fun|familiar|alive|lived|believ)\w*|(amaz|great|good|nice|excellent|beaut|stun|gorg|fantas|incred|superb|perfect|solid|impress|best|insane|awesome|wonder|phenom|brillian|photo|hyper|realis|love|very|so|highly)\w*\b.{0,22}(graphic|visual|render|texture|lighting|environment|level design|house|home|mansion|detail|art |design|realis|looking|scenery|aesthetic)\w*",
 r"(画面|画质|画风|建模|场景|房子|细节|美术|地图|光影|室内).{0,12}(好|棒|优|强|佳|真实|逼真|精|顶|美|细|高|牛|出色|不错|满分|超|写实|用心|满|巧)|逼真|写实|精美|精良",
 r"(график|графон|визуал|картинк|реалист|детал|дом|локац|проработ)\w*.{0,30}(отличн|хорош|красив|шикар|крут|прекрас|потряс|топ|10|реалист|супер|бомб|велик|прият|качеств|интерес|огром)\w*|(отличн|хорош|красив|шикар|крут|прекрас|потряс|реалист|приятн|качествен|детальн)\w* .{0,18}(график|графон|визуал|картинк|дом|локац|детал)\w*",
 r"(grafik|optik|haus|detail|umgebung|design)\w*.{0,30}(gut|super|toll|geil|schön|top|klasse|genial|realist|hammer|nice)|(gut|super|toll|geil|schön|genial|realist|liebevoll)\w* .{0,20}(grafik|optik|haus|detail|umgebung|design)",
 r"(graphi|visuel|maison|décor|détail)\w*.{0,30}(beau|magnif|réalis|super|excel|incroy|sublim|parf|bon|top)|(beau|magnif|réalis|super|sublim|parf)\w* .{0,20}(graphi|visuel|maison|décor)",
 r"(gr[aá]fic|visual|casa|detal|escenari|cenári|ambient)\w*.{0,30}(buen|bom|boa|bonit|lind|incre|incr|excel|realis|hermos|perfe|genial|ótim|magn|brutal)|(buen|bom|boa|bonit|lind|incre|incr|excel|realis|hermos|perfe|genial|ótim)\w* .{0,20}(gr[aá]fic|visual|casa|detal|escenari|cenári)",
 r"그래픽|비주얼|디테일|グラフィック|リアル|映像|美し|grafikler|gerçekçi|detay|графік|grafika|látvány|grafica"]
T['p-house2']=('P',HOUSE2)
JS=[r"jump[- ]?(scare|scary|sacre|skare)\w*|jumpscare\w*|cheap (scare|trick|thrill|shock)\w*|突脸|突然.{0,4}吓|跳脸|跳吓|jump ?sc|高能|回头杀|скример\w*|скримм\w*|скрим\w*|jumpscare|schockmoment\w*|schreckmoment\w*|점프 ?스케어|갑툭튀|ジャンプスケア|びっくり|驚かせ|screamer\w*|sustos? (barat|facil|fácil|gratuit)\w*|bu!|惊吓点|驚嚇|突發"]
T['p-js']=('P',JS)
# plain word counts of 08 (nobody judged the hits)
SOUND=r"\bsounds?\b|sound ?(design|track|scape|effect)\w*|\bmusic\w*|\baudio|\bost\b|\bnoises?\b|音效|声音|音乐|配乐|声效|звук\w*|музык\w*|саунд\w*|geräusch\w*|\bmusik|\bton\b|소리|사운드|음악|음향|サウンド|音楽|効果音|müzik|sesler\w*|sonid\w*|música|sonor\w*|\bsom\b|musique|bruit\w*|dźwięk\w*|muzyk\w*"
PT=r"P\.T\.|\bPT\b|P\.T\b|Silent Hills|playable teaser"
RANDOM=r"random\w*|unpredict\w*|随机|случайн\w*|рандом\w*|непредсказ\w*|zufäll\w*|unvorherseh\w*|랜덤|ランダム|rastgele|aléatoire\w*|aleat[oó]ri\w*|impr[eé]vis\w*|losow\w*"
PERF=r"optimi[sz]\w*|performance|\bfps\b|frame ?rate\w*|优化|帧|оптимиз\w*|최적화|最適化|optimiza\w*|otimiza\w*"
LIGHT=r"\blamps?\b|\bcandles?\b|\blighters?\b|灯泡|打火机|蜡烛|开灯|关灯|ламп\w*|свеч\w*|зажигалк\w*|kerze\w*|feuerzeug\w*|lampe\w*|전구|라이터|양초|電球|ライター|çakmak|encendedor|mechero|isqueiro|lâmpada\w*"
JUMP=r"jump[- ]?scare\w*|cheap scare\w*|突脸|跳脸|跳吓|скример\w*|скрим\w*|점프 ?스케어|갑툭튀|ジャンプスケア|screamer\w*|高能"
SANITY=r"sanity"
# 09-9 price: list written afterwards; the 79 themselves were counted in check 3
T['n-price']=('N',[r"price\w*|pricey|expensive|overpriced|\bsales?\b|discount|worth|\bmoney\b|\bbucks\b|dollars?|euros?\b|[$€£₽¥]|\d+ ?(usd|eur|тл|tl|руб|р\b|元|块|원|円)|cheap|full cost|\bcost|价格|打折|折扣|史低|值|贵|цен[аыуе]|скидк|дорог|денег|руб|распродаж|preis|teuer|sale|rabatt|geld|가격|할인|세일|비싸|정가|값|セール|値段|価格|高い|割引|fiyat|indirim|pahalı|para\b|prix|promo|solde|cher\b|argent|precio|preço|oferta|rebaja|descuento|promoção|caro|dinero|dinheiro|cen[aęy]|promocj|przecen|prezzo|sconto|ціна|знижк|árú|akció"])
