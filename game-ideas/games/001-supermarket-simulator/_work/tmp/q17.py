exec(open('tmp/chk.py',encoding='utf-8').read())
def cnt(rx,name):
    p=re.compile(rx,re.I)
    hits=[r for r in R if p.search(r['text'])]
    print(name,len(hits),' '.join(r['n'] for r in hits[:40]))
cnt(r"\bbirds?\b|birdsong|pájaro|passar|oiseau|vogel|птиц|鸟|鳥|kuş sesi|ptak",'birds')
cnt(r"phrases?|same (line|voice|sound)|el original|voice lines?|repeat.{0,30}(sound|voice|phrase)|(sound|voice|phrase).{0,30}repeat|frases|реплик|фраз","phrases")
cnt(r"own music|my own music|custom music|play music|música própria|propia música|своя музыка|свою музыку|eigene Musik|自定义音乐|kendi müzik|ma musique|ma propre musique","own music")
cnt(r"music|música|musique|musik|музык|音乐|音樂|müzik|BGM","music")
