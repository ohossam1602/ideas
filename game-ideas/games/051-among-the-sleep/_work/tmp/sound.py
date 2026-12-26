import json, re, random
rows = [json.loads(l) for l in open("D:/Omar Games/games/051-among-the-sleep/_work/reviews/raw.jsonl", encoding="utf-8")]
rx = re.compile(r"sound|music|\bvoice|\baudio|lullaby|звук|музык|озвуч|голос|Musik\b|Geräusch|Stimme|musique|bande.son|\bsons?\b(?= (d'ambiance|sont|est))|sonido|música|\bvoces\b|声音|音乐|音效|配音|müzik|seslendirme|\bsesler|trilha|áudio|\bsom\b|dźwięk|muzyk", re.I)
for k in "PN":
    hits = []
    for r in rows:
        if r.get("n", "")[:1] != k:
            continue
        t = re.sub(r"\s+", " ", r.get("text") or "")
        m = rx.search(t)
        if m:
            hits.append((r["n"], t[max(0, m.start() - 70): m.end() + 70]))
    print(k, "hits", len(hits))
    if k == "P":
        random.seed(51)
        for n, s in sorted(random.sample(hits, 45), key=lambda x: int(x[0][1:])):
            print(n, "|", s)
