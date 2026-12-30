import json,re
rows=[r for r in (json.loads(l) for l in open('/home/user/gmwork/games/081-it-takes-two/_work/reviews/raw.jsonl',encoding='utf-8')) if r.get('n')]
A=r'music|soundtrack|музык|саундтрек|音乐|音樂|配乐|música|musique|musik|müzik|音楽|음악'
B=A+r'|配樂|(?<![a-z])BGM(?![a-z])|(?<![a-z])OST(?![a-z])|музик|muzyk|banda sonora|trilha sonora|曲调|曲子|樂曲|乐曲'
for name,p in (('A',A),('B',B),('sound',r'\bsound|звук|озвуч|声音|音效|聲音|sonido|\bsom\b|\bson\b|ses\b|소리|사운드')):
    r=re.compile(p,re.I)
    n=[x['n'] for x in rows if x['n'][0]=='N' and r.search(x['text'])]; q=[x['n'] for x in rows if x['n'][0]=='P' and r.search(x['text'])]
    print(name,len(n),len(q))
    if name=='B': extra=[x for x in rows if re.search(p,x['text'],re.I) and not re.search(A,x['text'],re.I)]; print([ (x['n'],re.search(p,x['text'],re.I).group(0)) for x in extra])
