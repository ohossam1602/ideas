exec(open('tmp/chk.py',encoding='utf-8').read())
def cnt(rx,kind=None):
    p=re.compile(rx,re.I)
    hits=[r for r in R if (kind is None or r['kind']==kind) and p.search(r['text'])]
    print(len(hits), rx[:60], ' '.join(r['n'] for r in hits[:30]))
cnt(r'dlc','negative')
cnt(r'penn|\bcent|céntimo|centavo|centime|копе|硬币|硬幣|1円|セント|kuruş|bozuk|grosz')
cnt(r'\bbat\b|baseball|бит[ауойы]|бейсбол|\bbate\b|batte|taco de beisebol|棒球|球棒|バット|sopa|beyzbol|schläger|kij','positive')
cnt(r'\bbat\b|baseball|бит[ауойы]|бейсбол|\bbate\b|batte|taco|棒球|球棒|バット|sopa|beyzbol|schläger|kij|beat|smack|hit (the|a|them|people|customer)|whack|bonk','positive')
