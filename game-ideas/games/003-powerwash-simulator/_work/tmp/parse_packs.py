import glob, re, json
base = 'D:/Omar Games/games/003-powerwash-simulator/_work/pages/'
packs = {
 'Tomb Raider': ['Croft Manor', "Lara Croft's Obstacle Course and Quad Bike", "Lara Croft's Jeep and Motorboat", "Croft Manor's Maze", "Croft Manor's Treasure Room"],
 'Midgar': ['Hardy-Daytona & Shinra Hauler', 'Scorpion Sentinel', 'Seventh Heaven', 'Mako Energy Exhibit', 'Airbuster'],
 'SpongeBob': ['Conch Street', 'Bikini Bottom Bus', 'Krusty Krab', 'Patty Wagon', 'The Invisible Boatmobile', 'The Mermalair'],
 'Back to the Future': ["Doc Brown's Van", 'The Time Machine', 'Hill Valley Clocktower', 'The Holomax Theater', "Doc's Time Train"],
 'Warhammer': ['Land Raider', 'Redemptor Dreadnought', 'Imperial Knight Paladin', 'Rogal Dorn Battle Tank', 'Thunderhawk'],
 'Alice': ['Wonderland Entrance Hall', "White Rabbit's House", "Caterpillar's Mushroom", 'Mad Tea Party', "Queen of Hearts' Court"],
 'Shrek': ['Duloc', "Hansel's Honeymoon Hideaway", "Shrek's Swamp", "Fairy Godmother's Potion Factory", "Dragon's Lair"],
 'Wallace & Gromit': ["Wallace & Gromit's Dining Room & Kitchen", "Wallace & Gromit's House", 'The Knit-O-Matic', "Wallace & Gromit's Vehicles", 'The Moon Rocket'],
}
def url2name(u):
    return u.split('/wiki/')[-1].replace('%27', "'").replace('%26', '&').replace('_', ' ')
pages = {}
for f in glob.glob(base + 'powerwashsimulator-wiki-gg-wiki-*.txt'):
    t = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'^ADDRESS: (\S+)', t, re.M)
    if m: pages[url2name(m.group(1))] = t
out = []
for pack, names in packs.items():
    for n in names:
        t = pages.get(n)
        if t is None:
            out.append({'pack': pack, 'name': n, 'missing': True}); continue
        def after(label):
            m = re.search(r'^' + re.escape(label) + r'\s*\n\s*\n(.+?)\n', t, re.M)
            return m.group(1).strip() if m else ''
        d = {'pack': pack, 'name': n, 'client': after('Client'), 'address': after('Address')}
        m = re.search(r'Detail Value\s*\n\s*\n\s*(\$[\d,.]+)', t); d['value'] = m.group(1) if m else ''
        m = re.search(r'## Types of Dirt(.*?)\n## ', t, re.S)
        d['dirt'] = [x.strip()[2:] for x in m.group(1).split('\n') if x.strip().startswith('- ')] if m else []
        m = re.search(r'\n## Details(.*?)\n## ', t, re.S)
        parts = []
        if m:
            for line in m.group(1).split('\n'):
                line = line.strip()
                if not line.startswith('|'): continue
                c = [x.strip() for x in line.strip('|').split('|')]
                if len(c) >= 2 and re.match(r'^\d+$', c[1]):
                    parts.append((c[0], int(c[1]), c[2] if len(c) > 2 else ''))
                elif len(c) >= 2 and c[0] != 'Description' and re.match(r'^\$[\d,.]+', c[-1]):
                    q = re.search(r'\((\d+)\)\s*$', c[0])
                    parts.append((re.sub(r'\s*\(\d+\)\s*$', '', c[0]), int(q.group(1)) if q else 1, c[-1]))
        d['kinds'] = len(parts); d['parts'] = sum(p[1] for p in parts)
        d['top'] = [(p[0], p[1]) for p in sorted(parts, key=lambda p: -p[1])[:3]]
        s = 0.0
        for p in parts:
            mm = re.match(r'^\$([\d,.]+)', p[2])
            if mm: s += float(mm.group(1).replace(',', ''))
        d['sum'] = s
        tr = re.search(r'\n## Trivia(.*?)(\n## |$)', t, re.S)
        triv = [x.strip('- ').strip() for x in tr.group(1).split('\n') if x.strip()] if tr else []
        d['access'] = ' / '.join(x for x in triv if re.search(r'access equipment|step stool|ladder|scaffold', x, re.I))[:300]
        d['gnome'] = ' / '.join(x for x in triv if re.search(r'gnome', x, re.I))[:200]
        out.append(d)
json.dump(out, open('D:/Omar Games/games/003-powerwash-simulator/_work/tmp/wiki-packs.json', 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
for d in out:
    if d.get('missing'): print('MISSING', d['name']); continue
    print('%s | %s | %s | k %d p %d sum %.2f | %s | %s | A: %s' % (d['name'], d['client'][:20], d['value'], d['kinds'], d['parts'], d['sum'], ','.join(d['dirt']), '; '.join('%s x%d' % x for x in d['top']), d['access'][:80]))
