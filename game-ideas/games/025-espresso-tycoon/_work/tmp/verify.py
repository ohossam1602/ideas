import json,re,sys
rows=[json.loads(l) for l in open('D:/Omar Games/games/025-espresso-tycoon/_work/reviews/raw.jsonl',encoding='utf-8')]
T={
'ai':r'(?<![A-Za-z])(AI|A\.I\.|Ai-|ai generated|ai-generated|AI-)(?![A-Za-z])|(?<![A-Za-zÀ-ÿ\'’])IA(?![A-Za-z])|人工智能|AI|нейросет|нейронк|\bИИ\b|인공지능|(?<![A-Za-z])KI(?![A-Za-z])|yapay zeka|生成AI',
'thief':r'(?i:\bthie(f|ves)\b|\brobbe[dr]|\brobbery|\bsteal(ing)? (my|your|the)|security|burglar|\bguards?\b)|小偷|保安|警備|泥棒|도둑|경비|\bвор(а|ы|ов|ам|ами|у)?\b|вор(овс|уют)|охран(а|ник)|Dieb|Sicherheits(dienst|personal|kraft)|(?i:\bvoleur|\bladr(ón|ones|ão|ões)|\bладр|\bhırsız|złodzie|ochron)',
'restock':r'(?i:restock|refill|\border(ing)? (supplies|ingredients|stock)|supply (order|management)|run out of (stock|supplies|ingredients))|补货|進貨|进货|补充|在庫|발주|재고|заказыват|пополн|закуп|nachbestell|Bestell|réappro|reabastec|repor estoque|estoque|uzupełn|tedarik|malzeme sipar',
'aircon':r'(?i:air ?con|\bAC\b|wi-?fi|router|socket|plug|outlet|klima|climatisation|prise|steckdose|gniazd|klimatyzac)|空调|空調|插座|路由|网络|エアコン|コンセント|에어컨|콘센트|кондиционер|розетк|Wi-Fi|вайфай|ar condicionado|tomada',
'trend':r'(?i:\btrends?\b|tendance|tendencia|tendência)|潮流|流行|趋势|トレンド|트렌드|тренд|мода',
'transl':r'(?i:translat|locali[sz]|traduc|übersetz|tłumacz|çeviri)|翻译|翻譯|翻訳|번역|перевод|локализац',
'grow':r'(?i:\bexpan(d|sion)\b|\bchain\b|franchise|more (shops|stores|cafes|cafés)|second (shop|store|cafe|café|location)|multiple (shops|stores|cafes|cafés|locations)|empire|Imperium|Kette|erweitern|agrandir|expandir|franquia|sieć|rozbudow)|扩张|扩建|连锁|扩大|擴張|拡張|支店|확장|체인|расшир|сеть|филиал|империю|империи',
'restart':r'(?i:start(ing)? (over|again)|from scratch|reset|every (mission|level|map).{0,40}(start|again|new)|los(e|ing) (your|all|the)|carry over|trashed)|从头|重新开始|重来|清零|一から|最初から|처음부터|заново|с нуля|von vorn|neu anfangen|recommencer|desde (cero|o zero)|do zera|od nowa|sıfırdan',
'uncanny':r'(?i:uncanny|\bstiff|creepy|janky|\bugly\b|hässlich|brzyd|feo\b|feia|moche|çirkin)|僵硬|恐怖|不自然|丑|醜|キモ|不気味|어색|못생|деревян|крипов|жутк|уродлив',
'bore':r'(?i:\bboring\b|repetiti|monoton|shallow|\bbored\b|\bdull\b|langweil|eintönig|ennuy|répétit|aburrid|chato|monótono|repetitivo|nudn|nudzi|sıkıcı|noioso|ripetitiv)|无聊|重复|没意思|枯燥|単調|飽き|退屈|つまらな|지루|반복|скучн|однообраз|надоед|надоел|приеда',
'price':r'(?i:\bprice\b(?! margin)|\bpriced\b|expensive|not worth|overpriced|\bcost(s)? (too|a lot)|\$\d+|teuer(?![a-z])|\bPreis\b|prix|precio|preço|cena\b|fiyat)|价格|太贵|不值|原价|値段|가격|цен[аыуе]\b|дорог|стоит .{0,10}(руб|денег)',
'perf':r'(?i:crash|freez|\blag(s|gy|ging)?\b|\bfps\b|performan|optimi[sz]|black screen|white screen|stutter|slideshow|ruckel|Absturz|abstürz|plante|travou|trava(ndo|mento)|se congela)|闪退|卡顿|优化|黑屏|白屏|死机|вылет|тормоз|зависа|лаг|クラッシュ|フリーズ|重い|최적화|튕|렉',
'staff':r'(?i:\bstaff\b|employee|\bworkers?\b|salar|\bwages?\b|barista|Angestellt|Mitarbeiter|Gehalt|Lohn|employé|salaire|empleado|funcion[aá]rio|sal[aá]rio|pracownik|çalışan|maaş)|员工|工资|薪|店員|従業員|給料|직원|급여|월급|работник|персонал|сотрудник|зарплат',
'absurd':r'(?i:mayo|absurd|ridiculous|weird|unrealistic|nonsense|lächerlich|unrealistisch|absurde|bizarre)|蛋黄酱|离谱|奇怪|不合理|マヨ|おかしい|마요|이상한|майонез|странн|нелеп|бред',
}
which=sys.argv[1]; kind=sys.argv[2]; w=int(sys.argv[3]) if len(sys.argv)>3 else 60
p=T[which]
h=[r for r in rows if (r.get('n') or '').startswith(kind) and re.search(p,r.get('text') or '')]
print(which,kind,len(h),'helpful',sum(r.get('helpful') or 0 for r in h))
for r in h:
    t=re.sub(r'\s+',' ',r['text'])
    m=re.search(p,t)
    print(r['n'],t[max(0,m.start()-w):m.end()+w])
