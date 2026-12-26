import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
p=re.compile(r'radio|radyo|rádio|radiophon|announc|tannoy|intercom|\bdj\b|music|musik|música|musica|musique|muzyk|müzik|soundtrack|voice|voix|stimme|durchsage|voz\b|vozes|voces|locutor|annonce|电台|廣播|广播|音乐|音樂|配音|语音|語音|播报|播報|라디오|음악|방송|성우|радио|музык|озвуч|голос|диктор|ラジオ|音楽',re.I)
for k in('positive','negative'):
    rs=[r for r in rows if r['kind']==k]
    print(k,len(rs),sum(1 for r in rs if p.search(r['text'])))
