import json,re,sys,random
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8')]
P=[r for r in R if r['n'].startswith('P')]
pats={'story':r"story|storyline|histori|histoire|Geschichte|fabu[lł]|сюжет|剧情|劇情|故事|스토리|hik[aâ]ye|ストーリー|p[řr][ií]b[ěe]h|poveste|trama|narrativ",
'sound':r"sound|audio|sonor|\bson\b|\bsom\b|sonido|suono|звук|озвуч|声音|音效|聲音|声效|音乐|音樂|配音|音楽|音響|사운드|소리|dźwi[eę]k|udźwi|\bses\b|sesler|zvuk|ozvuč|\bTon\b|Geräusch|geluid|ljud|hangok|hangz|เสียง|noise|voice|music|música|musique|Musik|muzyk|музык"}
random.seed(7)
for name,p in pats.items():
    rx=re.compile(p,re.I)
    hits=[r for r in P if rx.search(r['text'])]
    print('=====',name,len(hits))
    for r in random.sample(hits,24):
        t=r['text'].replace('\n',' ')
        m=rx.search(t)
        a=max(0,m.start()-90); b=min(len(t),m.end()+110)
        print(r['n'],'::',t[a:b])
