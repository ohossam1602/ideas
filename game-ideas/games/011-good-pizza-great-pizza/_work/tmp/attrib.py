import re, sys, glob, os
sys.stdout.reconfigure(encoding='utf-8')

root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
rev = {}
for line in open(os.path.join(root, '_work', 'reviews.tsv'), encoding='utf-8', errors='replace'):
    p = line.rstrip('\n').split('\t')
    if len(p) < 8:
        continue
    rev[p[0]] = dict(kind=p[1], date=p[2], h1=p[3], h2=p[4], lang=p[5], help=p[6], text='\t'.join(p[7:]))


def norm(s):
    s = s.replace('\\n', ' ').replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    s = re.sub(r'\[/?[a-z0-9*=]+\]', ' ', s, flags=re.I)
    s = re.sub(r'\s+', ' ', s).strip().lower()
    return s


def contains(text, q):
    t = norm(text)
    parts = [norm(x).strip(' .,!?;:') for x in re.split(r'\.\.\.|…|\[\.\.\.\]', q)]
    pos = 0
    for part in parts:
        if len(part) < 2:
            continue
        i = t.find(part, pos)
        if i < 0:
            return False
        pos = i + len(part)
    return True


files = sorted(glob.glob(os.path.join(root, '[01]*.md'))) + [os.path.join(root, 'images', 'index.md')]
ID = r'\b[NP]\d{1,4}\b'
n_quotes = n_checked = 0
for f in files:
    name = os.path.basename(f)
    if name.startswith('12-'):
        continue
    for ln, line in enumerate(open(f, encoding='utf-8'), 1):
        for m in re.finditer(r'"([^"]{2,400})"|“([^“”]{2,400})”', line):
            q = m.group(1) or m.group(2)
            after = line[m.end():m.end() + 90]
            after_cut = re.split(r'"|“', after)[0]
            pm = re.search(r'\(([^()]*' + ID + r'[^()]*)\)', after_cut)
            where = 'after'
            if not pm:
                before = line[max(0, m.start() - 70):m.start()]
                before = re.split(r'"|”', before)[-1]
                pm2 = list(re.finditer(ID, before))
                if not pm2:
                    continue
                ids = [pm2[-1].group(0)]
                where = 'before'
                note = before
            else:
                ids = re.findall(ID, pm.group(1))
                note = after_cut[:pm.end()]
            n_quotes += 1
            marked = 'translated' in (note + after_cut).lower()
            found = [i for i in ids if i in rev and contains(rev[i]['text'], q)]
            missing = [i for i in ids if i not in rev]
            if missing:
                print(f'{name}:{ln} NO SUCH REVIEW {missing} for "{q[:80]}"')
            if found:
                n_checked += 1
                continue
            langs = sorted({rev[i]['lang'] for i in ids if i in rev})
            if marked and any(l not in ('english',) for l in langs):
                continue
            hits = [i for i, r in rev.items() if contains(r['text'], q)] if len(q) >= 8 else []
            print(f'{name}:{ln} [{where}] not in {ids} {langs} {"marked-translated" if marked else ""}: "{q[:110]}"  -> elsewhere: {hits[:5]}')
    # numbers next to a review id
    for ln, line in enumerate(open(f, encoding='utf-8'), 1):
        for m in re.finditer(r'\(([^()]*' + ID + r'[^()]*)\)', line):
            inside = m.group(1)
            ids = [i for i in re.findall(ID, inside) if i in rev]
            for num in re.findall(r'(\d[\d,]*)\s*(?:people|helpful|found|marked)', inside):
                v = num.replace(',', '')
                if ids and not any(rev[i]['help'] == v for i in ids):
                    print(f'{name}:{ln} HELPFUL {num} but {[(i, rev[i]["help"]) for i in ids]}')
            for num in re.findall(r'(\d[\d,]*)\s*(?:hours|h\b)', inside):
                v = float(num.replace(',', ''))
                ok = any(abs(float(rev[i]['h1'] or 0) - v) <= 1.5 or abs(float(rev[i]['h2'] or 0) - v) <= 1.5 for i in ids)
                if ids and not ok:
                    print(f'{name}:{ln} HOURS {num} but {[(i, rev[i]["h1"], rev[i]["h2"]) for i in ids]}')
        for m in re.finditer(r'(' + ID + r')[^()|.]{0,50}?\b(\d[\d,]*)\s*(?:people found|helpful)', line):
            i, num = m.group(1), m.group(2).replace(',', '')
            if i in rev and rev[i]['help'] != num:
                print(f'{name}:{ln} HELPFUL? {i} says {num}, data {rev[i]["help"]}')
print('quotes with a review number:', n_quotes, 'found in that review:', n_checked)
