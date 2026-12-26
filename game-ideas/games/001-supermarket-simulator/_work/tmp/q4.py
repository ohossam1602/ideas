exec(open('tmp/chk.py',encoding='utf-8').read())
def cnt(rx,kind,dfrom=None,dto=None,show_=0,w=60):
    p=re.compile(rx,re.I)
    pool=[r for r in R if r['kind']==kind and (dfrom is None or r['date']>=dfrom) and (dto is None or r['date']<=dto)]
    hits=[r for r in pool if p.search(r['text'])]
    print(f"{len(hits)} of {len(pool)} {kind} match /{rx[:80]}/")
    for r in hits[:show_]:
        m=p.search(r['text']); print('   ',r['n'],r['text'][max(0,m.start()-w):m.end()+w].replace('\n',' '))
cnt(r'\bDLCs?\b|ДЛС|длс','negative')
cnt(r'\bbat\b|baseball|бит[ауойы]\b|бейсбол|bate de|batte de|taco de beisebol|棒球|球棒|バット|sopa','positive')
cnt(r'penn(y|ies)|\bcents?\b|\bcentavos|céntimos|centimos|tower of coins|копе[йе]|硬币|硬幣|1セント|小銭','positive',show_=8)
cnt(r'penn(y|ies)|tower of coins|копейк|硬币塔','negative',show_=4)
cnt(r'\bwaiting\b|\bafk\b|progress bar|loading bar','negative')
cnt(r'stream|youtube|youtuber|twitch|vtuber','positive')
cnt(r'dizz|motion sick|nause|mare[oa]|тошн|кружит|укачив|酔い|眩晕|头晕|baş dön|midem|schwindel|übel|enjoo|tontura|nausée|vertige','negative')
cnt(r'crash|stutter|freez|\bfps\b|\blag','negative','2025-02-01','2025-06-30')
