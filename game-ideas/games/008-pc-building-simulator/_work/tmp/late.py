import json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
rows = [json.loads(l) for l in open(r'D:\Omar Games\games\008-pc-building-simulator\_work\reviews\raw.jsonl', encoding='utf-8') if l.strip()]
N = [r for r in rows if str(r.get('n', '')).startswith('N') and (r.get('text') or '').strip() and str(r.get('date')) >= '2025-01-01']
src = open('counts2b.py', encoding='utf-8').read()
ns = {}
exec(src.split('for name, pat')[0], ns)
rx = re.compile(ns['pats']['oldparts'], re.I)
part = re.compile(r'part|hardware|component|card|cpu|gpu|硬件|配件|显卡|处理器|cpu|комплект|желез|видеокарт|peça|placa|parça|donanım|teile|części|podzesp|부품|パーツ|piezas|componentes|hardw', re.I)
hit = [r for r in N if rx.search(r['text'])]
other = [r for r in N if not rx.search(r['text']) and part.search(r['text'])]
print(len(N), 'late;', len(hit), 'hits;', len(other), 'other with part words')
for r in other:
    t = re.sub(r'\s+', ' ', r['text'])
    m = part.search(t)
    print(f"{r['n']}: {t[max(0, m.start() - 60):m.end() + 70]}")
