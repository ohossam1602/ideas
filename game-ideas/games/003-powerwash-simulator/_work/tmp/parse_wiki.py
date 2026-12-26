import glob, re, json, io, sys
base = 'D:/Omar Games/games/003-powerwash-simulator/_work/pages/'
out = []
for f in sorted(glob.glob(base + 'powerwashsimulator-wiki-gg-wiki-clean*.txt')):
    t = open(f, encoding='utf-8', errors='replace').read()
    d = {'file': f.split('/')[-1]}
    m = re.search(r'^ADDRESS: (\S+)', t, re.M); d['url'] = m.group(1) if m else ''
    d['name'] = d['url'].split('/wiki/')[-1].replace('%27', "'").replace('_', ' ')
    def after(label):
        m = re.search(r'^' + re.escape(label) + r'\s*\n\s*\n(.+?)\n', t, re.M)
        return m.group(1).strip() if m else ''
    d['address'] = after('Address')
    d['client'] = after('Client')
    m = re.search(r'Detail Value\s*\n\s*\n\s*(\$[\d,.]+)', t); d['value'] = m.group(1) if m else ''
    m = re.search(r'^Completion\s*\n\s*\n\s*(\$[\d,.]+)', t, re.M); d['bonus'] = m.group(1) if m else ''
    m = re.search(r'Unlocked At\s*\n(.*?)\nHelps to Unlock', t, re.S)
    d['unlock'] = ' '.join(x.strip() for x in m.group(1).split('\n') if x.strip()) if m else ''
    m = re.search(r'## Types of Dirt(.*?)\n## ', t, re.S)
    d['dirt'] = [x.strip()[2:] for x in m.group(1).split('\n') if x.strip().startswith('- ')] if m else []
    m = re.search(r'\n## Details(.*?)\n## ', t, re.S)
    parts = []
    if m:
        for line in m.group(1).split('\n'):
            line = line.strip()
            if not line.startswith('|'):
                continue
            c = [x.strip() for x in line.strip('|').split('|')]
            if len(c) >= 2 and re.match(r'^\d+$', c[1]):
                parts.append((c[0], int(c[1]), c[2] if len(c) > 2 else ''))
            elif len(c) >= 2 and c[0] != 'Description' and re.match(r'^\$[\d,.]+', c[-1]):
                q = re.search(r'\((\d+)\)\s*$', c[0])
                parts.append((re.sub(r'\s*\(\d+\)\s*$', '', c[0]), int(q.group(1)) if q else 1, c[-1]))
    d['kinds'] = len(parts)
    d['parts'] = sum(p[1] for p in parts)
    d['top'] = [p[0] + ' x' + str(p[1]) for p in sorted(parts, key=lambda p: -p[1])[:4]]
    d['partnames'] = [p[0] for p in parts]
    tr = re.search(r'\n## Trivia(.*?)(\n## |$)', t, re.S)
    triv = [x.strip('- ').strip() for x in tr.group(1).split('\n') if x.strip()] if tr else []
    d['access'] = ' / '.join(x for x in triv if re.search(r'access|step stool|ladder|scaffold', x, re.I))[:300]
    d['gnome'] = ' / '.join(x for x in triv if re.search(r'gnome', x, re.I))[:300]
    d['trivia'] = triv
    out.append(d)
json.dump(out, open('D:/Omar Games/games/003-powerwash-simulator/_work/tmp/wiki-jobs.json', 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
for d in out:
    print('%s | %s+%s | k %d p %d | %s | top: %s' % (d['name'].replace('Clean The ',''), d['value'], d['bonus'], d['kinds'], d['parts'], ','.join(d['dirt']), '; '.join(d['top'])))
