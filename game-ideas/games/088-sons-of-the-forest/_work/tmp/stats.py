import json,re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
print(list(rows[0].keys())); 
neg=[r for r in rows if r['n'].startswith('N')]; pos=[r for r in rows if r['n'].startswith('P')]
def hrs(r):
    for k in ('hours','hours_at_review','h','playtime'): 
        if k in r: return float(r[k] or 0)
import collections
for name,s in (('N',neg),('P',pos)):
    b=collections.Counter()
    for r in s:
        h=hrs(r)
        if h is None: continue
        b['<2' if h<2 else '2-10' if h<10 else '10-30' if h<30 else '30-100' if h<100 else '100+']+=1
    print(name,len(s),b)
def per(r):
    d=r['date']
    return 'EA' if d<'2024-02-22' else '2024' if d<'2025-01-01' else '2025' if d<'2026-01-01' else '2026'
L={'story/ending':r'story|ending|plot|histoire|history|geschichte|сюжет|концовк|剧情|結末|结局|结尾|hikaye|historia|fabu|스토리|ストーリー|história|storia',
'bugs/crash':r'\bbug|crash|glitch|баг|вылет|краш|闪退|崩溃|BUG|absturz|plantage|hata|버그|튕|バグ|błęd|erro|errores',
'base no use':r'(base|building|build|house|shelter).{0,80}(pointless|useless|no reason|not needed|no point|no purpose|unnecessary|worthless|don.t need)|(pointless|useless|no reason|no point|no purpose).{0,60}(base|build|house)|建(家|房|造).{0,30}(没用|没有意义|没必要|意义)|基地.{0,30}(没用|没有意义|没必要|意义)|баз.{0,50}(бесполез|не нуж|нет смысла|смысла нет|незачем)|(смысл|зачем).{0,30}(строить|баз)|üs.{0,30}gerek',
'map empty':r'(map|world|island|karte|harita|carte|mapa|карт|остров|地图|맵|マップ).{0,60}(empty|too big|huge|large|leer|boş|vide|vac[ií]|пуст|огромн|больш|空|太大|大而|텅|넓|広)|(empty|пуст|leer|空旷|boş|vide).{0,40}(map|world|карт|мир|地图|harita|carte|karte)',
'worse than first':r'(first|original|prequel|the forest|1st|erste|перв|一代|前作|第一部|ilk oyun|premier|1편|전작|primer|jedynk).{0,80}(better|superior|prefer|more fun|besser|лучше|好玩|更好|强|不如|daha iyi|meilleur|mejor|낫|lep)|不如(一代|前作|第一)|(worse|inferior|хуже|daha kötü|schlechter).{0,50}(first|original|forest|перв|ilk|erste|teil)',
'multiplayer':r'multiplayer|co-?op|disconnect|lobby|мультиплеер|联机|多人|mehrspieler|çok oyunculu|multijoueur|멀티',
'attacks/raids':r'(constant|endless|non.?stop|every (day|night|minute|5 min|few)).{0,60}(attack|raid|cannibal|enem|mutant|wave|horde)|(attack|raid|wave|horde)s?.{0,40}(constant|endless|non.?stop|every (day|night))',
}
import itertools
for name,s in (('N',neg),('P',pos)):
    c=collections.Counter(per(r) for r in s); print(name,dict(c))
    for k,p in L.items():
        rx=re.compile(p,re.I); cc=collections.Counter(per(r) for r in s if rx.search(r.get('text') or r.get('review') or ''))
        print('  ',k,sum(cc.values()),{x:f"{cc[x]} ({100*cc[x]//c[x]}%)" for x in ('EA','2024','2025','2026')})
