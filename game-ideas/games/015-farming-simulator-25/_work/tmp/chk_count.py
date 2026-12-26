import json, re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
pos=[r for r in R if r['kind']=='positive' and len(r['text'].split())>1 or (r['kind']=='positive' and len(r['text'])>8)]
neg=[r for r in R if r['kind']=='negative']
P=[r for r in R if r['kind']=='positive']
print('pos',len(P),'neg',len(neg))
def cnt(rx, S):
    rx=re.compile(rx,re.I); h=[r for r in S if rx.search(r['text'])]; return h
sound=r"\bsounds?\b|\bsounding\b|\bmusic\b|sonido|\bsons?\b|\bbruit|sonorit|klang|sounds|geräusch|\bton\b|dźwięk|muzyk|звук|музык|ses efekt|sesler|声音|音效|音乐|音樂|사운드|음악"
h=cnt(sound,P)
print('positive mention sound/music:',len(h))
for r in h:
    t=r['text']; m=re.search(sound,t,re.I)
    print(r['n'], t[max(0,m.start()-60):m.end()+60].replace('\n',' '))
print('=== multiplayer neg')
mp=r"multiplayer|multi-player|multi player|coop|co-op|cooperat|server|crossplay|cross-play|cross play|мультиплеер|мультик|кооп|сервер|联机|聯機|連線|멀티|multijoueur|multijugador|multigiocatore|wieloosob|multiplay|MP\b|mehrspieler|çok oyunculu"
h=cnt(mp,neg); print(len(h))
print('=== mud/ruts positive')
mud=r"\bmud|\bruts?\b|deform|boue|ornière|barro|lama\b|atolei|schlamm|matsch|fahrspur|błot|koleiny|грязь|грязи|колея|деформ|çamur|泥|车辙|車轍|轍|진흙|fango|solco"
h=cnt(mud,P); print(len(h))
