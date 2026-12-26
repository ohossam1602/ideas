import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open('D:/Omar Games/games/004-house-flipper/_work/reviews/raw.jsonl',encoding='utf-8')]
pat=re.compile(r"音效|声音|звук|озвуч|\bson(ido)?s?\b|\bsom\b|dźwięk|ses(ler)?\b|Geräusch|sounds?\b|audio|소리|サウンド|効果音|音が|bruit",re.I)
cl=re.compile(r"clean|mop|wip|scrub|sweep|broom|sponge|dirt|打扫|清洁|拖|擦|убор|уборк|мыт|limp|sprz|sauber|putz|nettoy|temizl|청소|掃除",re.I)
n=0
for r in rows:
    t=' '.join(r['text'].split())
    hits=[m for m in pat.finditer(t)]
    for m in hits:
        seg=t[max(0,m.start()-90):m.end()+90]
        if cl.search(seg):
            n+=1; print(r['n'],r['language'],'|',seg); break
print('TOTAL',n)
