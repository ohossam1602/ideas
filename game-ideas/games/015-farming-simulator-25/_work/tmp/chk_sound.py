import json, re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r"sound|soundtrack|\baudio\b|\bmusic|\bradio\b|sonido|banda sonora|trilha sonora|música|musique|bruitage|\bsons? (des|de la|du|dos|das|de los|das máquinas)\b|\bmusik|geräusch|klang|klänge|звук|озвуч|музык|радио|dźwięk|odgłos|muzyk|\bsesler|\bsesi\b|müzik|声音|音效|音乐|音樂|聲音|サウンド|音楽|ラジオ|소리|사운드|음악",re.I)
for k in ('positive','negative'):
    h=[r for r in R if r['kind']==k and rx.search(r['text'])]
    print(k,len(h))
    if k=='positive':
        for r in h:
            t=r['text'];m=rx.search(t)
            print(r['n'],'|',t[max(0,m.start()-70):m.end()+70].replace('\n',' '))
