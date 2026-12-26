import json, re, glob, sys
def norm(t):
    t = t.lower().replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    t = re.sub(r'\[/?[a-z0-9=*]+\]', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()
rev = {}
for l in open('_work/reviews/raw.jsonl', encoding='utf-8'):
    r = json.loads(l)
    rev[r['n']] = r
out = []
ids_used = set()
nq = 0
for f in sorted(glob.glob('0*.md') + glob.glob('1[01]*.md')):
    for ln, line in enumerate(open(f, encoding='utf-8'), 1):
        for m in re.finditer(r'\b([NP]\d{1,4})\b', line):
            ids_used.add(m.group(1))
        # votes
        for m in re.finditer(r'\b([NP]\d{1,4}), (\d+) (?:helpful )?votes?', line):
            i, v = m.group(1), int(m.group(2))
            if i not in rev or rev[i]['helpful'] != v:
                out.append('VOTES %s:%d %s says %d, file says %d' % (f, ln, i, rev.get(i, {}).get('helpful', -1), v))
        # quotes followed by ids
        for m in re.finditer(r'"([^"]+)"|“([^”]+)”', line):
            q = m.group(1) or m.group(2)
            rest = line[m.end(): m.end() + 120]
            p = re.match(r'[^"“|()]{0,25}\(([^()]*?\b[NP]\d{1,4}\b[^()]*)\)', rest)
            if not p:
                continue
            ids = re.findall(r'\b[NP]\d{1,4}\b', p.group(1))
            nq += 1
            parts = [norm(x).strip(' .,;:!?') for x in re.split(r'\.\.\.|…|\[\.\.\.\]', q)]
            ok = False
            for i in ids:
                if i in rev:
                    t = norm(rev[i]['text'])
                    if all(x in t for x in parts if x):
                        ok = True
            if not ok:
                lang = ','.join(rev[i]['language'] for i in ids if i in rev)
                missing = [i for i in ids if i not in rev]
                out.append('QUOTE %s:%d %s [%s]%s "%s" %s' % (f, ln, '+'.join(ids), lang, ' MISSING ' + ','.join(missing) if missing else '', q[:120], '(translated)' if 'translat' in rest[:60].lower() else ''))
unknown = sorted(i for i in ids_used if i not in rev)
sys.stdout.reconfigure(encoding='utf-8')
print('quotes with ids checked:', nq, '| ids used:', len(ids_used), '| unknown ids:', unknown)
for o in out:
    print(o)
