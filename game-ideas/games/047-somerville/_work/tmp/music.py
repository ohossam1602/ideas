import json,re,sys
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
mus=re.compile(r"\b(music|piano|soundtrack|score|musik|música|musique|muzyka|müzik|musica|trilha)\b|музык|音乐|配乐|钢琴|음악|音楽",re.I)
where=re.compile(r"\b(chas\w*|ending|the end|finale|final scene|last scene|reunion|reunit\w*|credits|first (step|time|look)|outside|opening|intro|drive|church|tower|cannon|festival|mine|cave|final|verfolg\w*|persecuci\w*|poursuite)\b|结局|追|开头|团聚|片尾",re.I)
for l in open("reviews/raw.jsonl",encoding="utf-8",errors="replace"):
    d=json.loads(l); t=d.get("text") or ""
    if not d.get("n"): continue
    for m in mus.finditer(t):
        seg=t[max(0,m.start()-100):m.end()+100]
        if where.search(seg):
            print(d["n"],"|",seg.replace("\n"," "));break
