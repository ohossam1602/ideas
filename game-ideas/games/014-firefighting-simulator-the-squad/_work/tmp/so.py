import json,re
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n')]
m=re.compile(r'sound|siren|voice|audio|horn\b|sirene|sirena|sereia|syren|сирен|звук|озвуч|声音|音效|サイレン|音声|사이렌|소리|dźwię|głos|ses\b|seslendirme|zvuk|hang(ok|hat)?\b|áudio|sonido|sonoro|bruit|klang|stimme|geräusch|sound',re.I)
hit=[r['n'] for r in rows if m.search(r['text'])]
print(len(hit))
