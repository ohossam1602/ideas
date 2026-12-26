"""Check the hours and helpful numbers written beside each quote against raw.jsonl."""
import json, re, sys, unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
BASE = Path(__file__).resolve().parents[2]


def norm(s):
    s = unicodedata.normalize('NFKC', s).lower()
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', s).strip()


reviews = []
with (BASE / '_work' / 'reviews' / 'raw.jsonl').open(encoding='utf-8') as fh:
    for line in fh:
        r = json.loads(line)
        r['_n'] = norm(r.get('text', ''))
        reviews.append(r)


def find(quote):
    q = norm(quote)
    hits = [r for r in reviews if q in r['_n']]
    if hits:
        return hits
    q2 = re.sub(r'[^\w ]', '', q)
    return [r for r in reviews if q2 in re.sub(r'[^\w ]', '', r['_n'])]


files = sys.argv[1:] or ['01', '02', '03', '05', '07', '08', '09']
bad = total = 0
for pref in files:
    for f in sorted(BASE.glob(pref + '-*.md')):
        for i, line in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
            for m in re.finditer(r'"([^"]{12,})"\s*\(([^)]*?\bh\b[^)]*)\)', line):
                quote, paren = m.group(1), m.group(2)
                hm = re.search(r'(\d+(?:\.\d+)?)\s*h\b', paren)
                if not hm:
                    continue
                claimed = float(hm.group(1))
                helpful = re.search(r'(\d+)\s*helpful', paren)
                total += 1
                hits = find(quote)
                if not hits:
                    print(f'{f.name}:{i}: not found in reviews (translated?) | {quote[:50]} | ({paren})')
                    continue
                ok = False
                for r in hits:
                    hours_ok = any(abs((r.get(k) or 0) - claimed) <= max(1.0, claimed * 0.06)
                                   for k in ('hours_then', 'hours_total'))
                    help_ok = not helpful or abs((r.get('helpful') or 0) - int(helpful.group(1))) <= 2
                    if hours_ok and help_ok:
                        ok = True
                if not ok:
                    bad += 1
                    info = '; '.join(f"{r['n']} then={r.get('hours_then')} total={r.get('hours_total')} helpful={r.get('helpful')}" for r in hits[:3])
                    print(f'{f.name}:{i}: MISMATCH | {quote[:50]} | ({paren}) | {info}')
print(f'checked {total}, mismatches {bad}')
