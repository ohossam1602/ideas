import re, random, glob
s = open('02-content.md', encoding='utf-8').read()
a = s.find('## 4. Goat forms'); b = s.find('## 5. Things')
rows = []
for l in s[a:b].split('\n'):
    c = [x.strip() for x in l.split('|')]
    if len(c) >= 5 and c[1] not in ('Form',) and not c[1].startswith('---'):
        rows.append((c[1], c[2], c[3]))
random.seed(11)
sample = random.sample(rows, 22)
pages = glob.glob('_work/pages/goatsimulator-wiki-gg-wiki-*.txt')
def find(name):
    key = re.sub(r'\(.*?\)', '', name).strip()
    cands = [key, key + ' Goat', key.replace(' Goat', '')]
    for k in cands:
        slug = re.sub(r'[^a-z0-9]+', '-', k.lower()).strip('-')
        for p in pages:
            if re.search(r'wiki-gg-wiki-%s-[0-9a-f]{5}\.txt$' % re.escape(slug), p.replace('\\', '/')): return p
    return None
for n, what, how in sample:
    p = find(n)
    print('#', n, '|', how[:110])
    if not p: print('   (no own page)'); continue
    t = open(p, encoding='utf-8').read()
    m = re.search(r'## Unlock[^\n]*\n(.*?)(\n## |\Z)', t, re.S)
    u = m.group(1).strip() if m else ''
    print('   WIKI:', ' '.join(u.split())[:200])
