import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
N=[d for d in R if d['kind'].startswith('neg')]
mp=r"(friend|multi|co-?op|online|server|host|join|together|с друз|друг|мульти|кооп|сервер|联机|多人|朋友|친구|멀티|같이|arkadaş|online|koop|freund|mehrspieler|zusammen|マルチ|フレンド|友|amigo|multijugador|ami\b|amis|znajom|multijoueur)"
bad=r"(can.?t|cannot|could ?n.?t|unable|not (work|able)|doesn.?t work|won.?t|\blag|connect|port|crash|bug|glitch|broken|desync|stutter|disconnect|fail|не (мог|работ|получ|удал|подключ)|лаг|подключ|порт|вылет|баг|连|卡|延迟|掉|崩|无法|不能|렉|버그|연결|안(됨|되|돼)|bağlan|gecik|olmuyor|çalışmıyor|hata|verbind|funktion|nicht|fehler|できない|繋が|ラグ|バグ|no (funciona|se puede|puede)|conect|não|ne (marche|fonctionne)|impossible|nie (dział|da))"
c=[d for d in N if re.search(mp,d['text'],re.I) and re.search(bad,d['text'],re.I)]
print(len(c))

bore=r"(boring|tedious|repetitive|chore|monoton|dull|скучн|нудн|однообраз|无聊|枯燥|重复|지루|노가다|반복|sıkıcı|sıkıl|langweilig|退屈|飽き|作業|aburrid|ennuy|chato|repetit|nud)"
from collections import Counter
y=Counter();b=Counter();t=Counter()
for d in N:
    yr=d['date'][:4]; t[yr]+=1
    if re.search(mp,d['text'],re.I) and re.search(bad,d['text'],re.I): y[yr]+=1
    if re.search(bore,d['text'],re.I): b[yr]+=1
for k in sorted(t): print(k,'n',t[k],'mp',y[k],'bore',b[k])

newer=r"(power ?wash|house ?flipper|crime ?scene|goblin|cleaner simulator|unpacking|PWS|파워워시|高压水枪|清道夫|мойк)"
nn=[d for d in N if d['date']>='2025-07']
print('newest n',len(nn),'mention newer games',sum(1 for d in nn if re.search(newer,d['text'],re.I)))
print('all neg mentioning newer games',sum(1 for d in N if re.search(newer,d['text'],re.I)))
import re
print('refund',sum(1 for d in N if d['refunded']=='True' or d['refunded'] is True))
