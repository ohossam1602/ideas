import re,glob,json
txt=''
for f in sorted(glob.glob('full/*.txt')): txt+=open(f,encoding='utf-8').read()+'\n'
txt=re.sub(r'(?<!\n)\n(?!\[)','',txt)
R=[]
for r in re.split(r'\n(?=\[[NP]\d+\|)',txt):
    m=re.match(r'\s*\[([NP]\d+)\|([^\]]*)\]',r)
    if m: R.append((m.group(1),m.group(2),r[m.end():]))
L={
'A music and sound':r'music|soundtrack|\bOST\b|sound design|音乐|音樂|配乐|配樂|музык|саундтрек|звук|musique|bande.son|musik|soundtrack|música|banda sonora|trilha|음악|사운드|브금|音楽|BGM|muzyk|müzik|colonna sonora|музик',
'B voices':r'voice act|voice.over|voiced|\bvoices?\b|配音|озвуч|doublage|synchron|doblaje|dublagem|성우|声優|dubbing|doppiaggio|seslendirme|accent',
'C look praised or named (art, style, graphics)':r'\bart\b|art.?style|visual|graphic|aesthetic|1.?bit|画风|畫風|画面|畫面|美术|美術|график|визуал|стил|graphi|grafi|gráfic|visuel|esthéti|그래픽|아트|グラフィック|grafik|画質',
'D wish to forget and play again':r'forget|erase my memory|wipe my (memory|brain)|amnesia|first time again|play (it|this) again|dementia|失忆|失憶|忘记|清除记忆|забыть|olvidar|borrar.{0,20}memoria|esquecer|oublier|기억.{0,6}(지우|지워)|안 ?한 ?뇌|記憶を(消|な)|vergessen|zapomnie|dimenticar|brain damage|memory loss',
'E feels like a detective / clever':r'detective|sherlock|genius|clever|smart|侦探|偵探|福尔摩斯|детектив|détective|detektiv|detetive|탐정|探偵|gumshoe|dedektif|investigador',
'F unique, nothing like it':r'unique|one.of.a.kind|nothing (else )?(quite )?like|never played anything|original|独特|獨特|独一无二|уникальн|unique|einzigartig|únic|유일|독특|唯一無二|benzersiz|unikat',
'G masterpiece / best':r'masterpiece|best (detective|puzzle|mystery|game)|神作|杰作|шедевр|chef.d.œuvre|meisterwerk|obra maestra|obra.prima|명작|갓겜|傑作|arcydzie|başyapıt|capolavoro',
'H story':r'story|narrat|\bplot\b|剧情|劇情|故事|叙事|敘事|сюжет|истори|histoire|scénario|geschichte|historia|história|스토리|ストーリー|物語|hikaye|storia',
'I no hand-holding':r'hand.?hold|hold(s|ing)? your hand|holds? your|spoon.?feed|за ручку|prend.{0,15}par la main|de la mano|pega na (sua )?mão|不会?手把手|respects? your|trusts? (you|the player)',
'J no jump from the book / walking back':r'fast.?travel|quick.?travel|teleport|directly from the (book|journal|log)|from the (book|journal|notebook)|walk(ing)? (back|to|around|all the way|across)|backtrack|传送|傳送|跑图|跑圖|跑来跑去|телепорт|быстр.{0,12}перемещ|allers?.retours?|téléport|순간이동|바로 (이동|갈)|ワープ|直接(进入|从|回|跳|看)|hin und her|ir andando|tornare',
'K waiting, not skippable, wisp':r'unskippable|can.?t skip|cannot skip|not skip|skip(ping)?\b|\bwait(ing|s)?\b|\btimer\b|wisp|smoke trail|fog|mist\b|cutscene|跳过|跳過|等待|白光|光球|光团|烟雾|雾|ждать|ожидан|пропустить|attendre|fumée|warten|esperar|humo|기다|스킵|待た|待つ|スキップ|光を|aspettare|bekle|czeka',
'L eyes, hard to see':r'eye.?strain|\beyes?\b|headache|migraine|hard to (see|tell|make out|distinguish|read|discern|identify)|can.?t (see|tell)|blurr|看不清|眼睛|眼|瞎|глаз|не видно|разобрать|yeux|ojos|olhos|augen|눈이|目が|見づら|見にく|göz|occhi|oczy|pixel',
'M sickness in 3D':r'motion.?sick|nause|\bdizz|vertigo|vomit|sick(ness)?\b|晕3d|晕 ?3|晕|暈|眩晕|укачива|тошн|mal de mer|nausée|mareo|mare(o|ar)|enjoo|멀미|酔|übel|mdłoś|mide bul',
'N guessing, brute force':r'guess|brute.?forc|trial.and.error|cheese|cheesing|猜|蒙|穷举|窮舉|枚举|排除法|试错|перебор|угад|наугад|devin|hasard|tâtonn|adivin|al azar|chut(e|ar|ô)|raten|geraten|찍|때려|当てずっぽう|総当|tahmin|zgad|a caso',
'O causes of death unclear':r'(spear|spik|stab|knif|claw|slash|impal|sword).{0,60}(spear|spik|stab|knif|claw|slash|impal|sword|dagger)|ambiguous|刀.{0,20}剑|剑.{0,20}刀|刀.{0,10}劍|死因|死法|формулиров|причин.{0,10}смерт|type de mort|causa.{0,12}muerte|causa.{0,8}morte|todesart|사인|死因',
'P translation':r'translat|locali[sz]|翻译|翻譯|汉化|漢化|перевод|traduc|traduz|übersetz|번역|오역|翻訳|ローカライズ|çeviri|tłumacz',
'Q accents and outside knowledge':r'accent|口音|акцент|akzent|acento|sotaque|억양|訛|aksan|akcent|native (english )?speaker|stereotyp|profil(e|ing)|racis|tattoo|纹身|紋身|татуир|tatou|tatua|문신',
'R no notes in the game':r'\bnotes?\b|notepad|note.?tak|pen and paper|笔记|筆記|记录功能|备注|заметк|записывать|bloc.?notes|prendre des notes|notizen|apuntar|anota|메모|メモ|notatk|appunt',
'S last chapter / ending disappoints':r'(ending|final chapter|last chapter|conclusion|finale|chapter 8|bargain).{0,120}(disappoint|unsatisf|anti.?climax|underwhelm|flat|lackluster|awful|let.?down|benign|dud|weak|whimper)|(disappoint|unsatisf|anti.?climax|underwhelm|let.?down).{0,80}(ending|final|chapter|conclusion)|结局.{0,30}(失望|平淡|仓促|草)|虎头蛇尾|高开低走|용두사미',
'T boring, repetitive':r'boring|bored|tedious|tedium|repetit|monoton|chore|slog|无聊|無聊|枯燥|重复|重複|乏味|скучн|нудн|однообраз|ennuy|répétit|langweil|eintönig|aburrid|repetitiv|tedios|chato|지루|반복|退屈|単調|sıkıcı|nudn|noios|ripetitiv',
'U price':r'\bprice|pricey|expensive|overpriced|\$ ?\d|\d ?(\$|€|dollars|euros|usd)|on sale|discount|价格|價格|原价|打折|史低|цен|скидк|prix|preis|precio|preço|가격|세일|값|値段|セール|fiyat|cena|prezzo',
'V achievement that needs a second run':r'captain.{0,30}(did it|achievement|every|all)|achievement.{0,120}(second|again|replay|twice|restart|save)|成就.{0,40}(二周目|重|存档|船长)|都是船长|船长干的|実績.{0,40}(周|船長)|도전과제',
'W with other people':r'with (my|a|some) (friend|wife|husband|partner|girlfriend|boyfriend|spouse|brother|sister|mom|mother|dad|father|son|roommate|fianc)|with friends|together with|over discord|和朋友|跟朋友|与朋友|с друз|с другом|вчетвером|втроём|avec (un|des|mon|ma) ami|con amig|com amig|mit freund|친구|友達|z żoną',
'X replay':r'replay|only (be )?play(ed)? (it )?once|one.time|once in a lifetime|二周目|多周目|再玩一遍|реиграб|rejou|wiederspiel|rejug|rejog|재플레이|다회차|リプレイ',
'Y papers please':r'papers,? ?please|paper,? ?please|请出示|請出示|пейперс|페이퍼|ペーパーズ',
'Z loud or repetitive music, sound mix':r'(music|sound|volume|audio).{0,60}(loud|repetit|annoy|drown|overpower|blar|same)|(loud|repetitive|annoying).{0,40}(music|sound)|separate (volume|audio|music)|volume (slider|control)',
}
out={}
for k,p in L.items():
    c=re.compile(p,re.I|re.S)
    n=[i for i,_,t in R if i[0]=='N' and c.search(t)]
    q=[i for i,_,t in R if i[0]=='P' and c.search(t)]
    out[k]=(len(n),len(q)); print(f'{k:55s} N {len(n):4d}  P {len(q):4d}')
print(sum(i[0]=="N" for i,_,_ in R),sum(i[0]=="P" for i,_,_ in R))
G={'Papers, Please':L['Y papers please'],'Outer Wilds':r'outer wilds|星际拓荒|星际扩荒','Case of the Golden Idol':r'golden idol','Roottrees are Dead':r'roott?rees|鲁特里','Her Story':r'her story|她的故事','Type Help':r'type help','Chants of Sennaar':r'sennaar|巴别塔圣歌','The Witness':r'the witness|见证者','Sherlock Holmes games':r'sherlock holmes (game|series|crimes|chapter)|crimes (&|and) punishment|frogwares','Ace Attorney':r'ace attorney|phoenix wright|逆转裁判|逆裁|逆転裁判|《逆转》','Vanishing of Ethan Carter':r'ethan carter','Tacoma':r'tacoma','What Remains of Edith Finch':r'edith finch|艾迪芬奇','L.A. Noire':r'l\.?a\.? noire','Danganronpa':r'danganronpa|弹丸','Ghost Trick':r'ghost trick|幽灵诡计','Unheard':r'unheard|疑案追声','Blue Prince':r'blue prince','Heavens Vault':r"heaven'?s vault",'Paradise Killer':r'paradise killer','Disco Elysium':r'disco elysium|极乐迪斯科','Portal':r'\bportal\b','Myst':r'\bmyst\b','Baba is You':r'baba is you','Seance of Blake Manor':r'blake manor','Forgotten City':r'forgotten city','Last Express':r'last express','Everybodys Gone to the Rapture':r'rapture','Gone Home':r'gone home','Dark Souls':r'dark souls|黑魂','Sudoku':r'sudoku|数独|數獨|судоку|soduku','Einstein or logic grid puzzle':r'einstein|эйнштейн|logic grid','Cluedo / Clue':r'cluedo|\bclue\b(?= (the|game))|настолк.{0,10}clue','Guess Who':r"guess who|qui est-ce|quién es quién|indovina chi|who.s who",'Sexy Brutale':r'sexy brutale','Invisible Hours':r'invisible hours','Contradiction':r'contradiction','Hypnospace':r'hypnospace','Strange Horticulture':r'strange horticulture','Lucifer Within Us':r'lucifer (within|among) us','Discworld Noir':r'discworld noir','Return to Monkey':r'monkey island','Batman Arkham':r'batman|蝙蝠侠'}
print()
for k,p in G.items():
    c=re.compile(p,re.I)
    n=[i for i,_,t in R if c.search(t)]
    if n: print(f'{k:32s}{len(n):4d}  N {sum(x[0]=="N" for x in n)} P {sum(x[0]=="P" for x in n)} ', ' '.join(n[:14]))
json.dump(out,open('wordcount.json','w'))
