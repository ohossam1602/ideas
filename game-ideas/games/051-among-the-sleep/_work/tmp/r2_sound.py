import json,re,sys
rx=re.compile(r"sound|music|\bvoice|\baudio|lullaby|звук|музык|озвуч|голос|Musik\b|Geräusch|Stimme|musique|bande.son|\bsons?\b(?= (d'ambiance|sont|est))|sonido|música|\bvoces\b|声音|音乐|音效|配音|müzik|seslendirme|\bsesler|trilha|áudio|\bsom\b|dźwięk|muzyk",re.I)
R=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]
print(sum(1 for r in R if r['kind']=='positive' and rx.search(re.sub(r'\s+',' ',r['text']))))
