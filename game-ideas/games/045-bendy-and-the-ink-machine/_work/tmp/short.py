import json, re, glob, sys
def norm(t):
    t = t.lower().replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', t).strip()
rev = {}
for l in open('_work/reviews/raw.jsonl', encoding='utf-8'):
    r = json.loads(l)
    rev[r['n']] = norm(r['text'])
allrev = ' '.join(rev.values())
sys.stdout.reconfigure(encoding='utf-8')
for f in sorted(glob.glob('0*.md') + glob.glob('1[01]*.md')):
    for ln, line in enumerate(open(f, encoding='utf-8'), 1):
        ids = re.findall(r'\b[NP]\d{1,4}\b', line)
        if not ids:
            continue
        for m in re.finditer(r'"([^"]+)"', line):
            q = m.group(1)
            if len(q.split()) >= 4:
                continue
            parts = [norm(x).strip(' .,;:!?') for x in re.split(r'\.\.\.|…', q)]
            if any(all(x in rev.get(i, '') for x in parts if x) for i in ids):
                continue
            here = all(x in allrev for x in parts if x)
            tr = '(translated)' if 'translat' in line[m.end():m.end() + 60].lower() else ''
            print('%s:%d "%s" ids=%s %s%s' % (f, ln, q, '+'.join(ids[:6]), 'in some review ' if here else 'NOT in cited reviews ', tr))
