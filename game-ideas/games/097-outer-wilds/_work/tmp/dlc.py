import json,re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf8')]
spec=re.compile(r'\bowl|\belks?\b|鹿人|鹿族|幽禁者|\bprisoner|\bprision|prisonni|lantern|灯火|离灯|slide reel|\bslides?\b|幻灯|diapo|diaproj|diaposit|the stranger|外星站|异星站|异乡|流れ者|이방인|\braft|\bbalsa|木筏|radeau|Floß|いかだ|плот\b|simulation|模拟世界|电子世界|梦境|梦中|梦里|dream ?world|monde des rêves|reduced? fright|减少惊吓|弱化|hydro|\bdam\b|水坝|大坝|presa\b|endless canyon|canyon|无尽峡谷|radio tower|无线电塔|vision torch|手杖|staff|узник|незнаком|сов(ы|а|ами)\b|олен|фонар|stealth|潜行|sneak|jump ?scare|darkness|пугающ|скрим|candle|蜡烛|吹灭|鳥|フクロウ|シカ|鹿|囚人|ランタン',re.I)
dlc=re.compile(r'\bdlc|echoes|expansion|眼之回响|длс|дополнен|extension|expansión|extensão|拡張|확장|\bstranger|鹿人|幽禁|\bprisoner|外星站',re.I)
import sys
n=0
for r in rows:
    t=re.sub(r'\s+',' ',r['text'])
    if not dlc.search(t): continue
    s=re.split(r'(?<=[.!?。！？;；])\s*',t)
    hit=[]
    for i,x in enumerate(s):
        ctx=' '.join(s[max(0,i-3):i+2])
        if spec.search(x) and dlc.search(ctx): hit.append(x[:330])
    if hit:
        n+=1; print('[%s]'%r['n'],' / '.join(hit[:8])[:1300])
print(n)
