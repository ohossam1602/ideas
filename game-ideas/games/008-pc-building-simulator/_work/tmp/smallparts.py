import re, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
txt = open(r'D:\Omar Games\games\008-pc-building-simulator\_work\steam\news.md', encoding='utf-8').read()
txt = txt[txt.index('## Texts'):]
posts = re.split(r'(?m)^### ', txt)[1:]

CATS = [
    ('Processor coolers, air', r'air cooler|cpu cooler(?!.*aio)(?!.*water)|cpu coolers \(air\)|^cooler'),
    ('All-in-one water coolers', r'aio|all.in.one|liquid cooler|water cooler'),
    ('Case fans', r'fan'),
    ('Power supplies', r'psu|power suppl'),
    ('Water loop: blocks', r'block'),
    ('Water loop: water-cooled cards', r'water.?cooled gpu'),
    ('Water loop: radiators', r'radiator'),
    ('Water loop: pumps and reservoirs', r'pump|reservoir'),
    ('Water loop: fittings, tubes, coolant', r'fitting|tube|tubing|coolant|fluid'),
    ('Cables', r'cable'),
    ('Keyboards', r'keyboard'),
    ('Mice and mats', r'mouse|mice|mat'),
    ('Headsets', r'headset'),
    ('Monitors', r'monitor'),
]


def cat_of(label):
    l = label.lower().strip().rstrip(':')
    if 'aio' in l or 'liquid cooler' in l or 'water cooler' in l or 'all-in-one' in l or 'all in one' in l:
        return 'All-in-one water coolers'
    if 'water cooled gpu' in l or 'water-cooled gpu' in l or 'gpu water' in l:
        return 'Water loop: water-cooled cards' if 'block' not in l else 'Water loop: blocks'
    if 'mouse mat' in l or 'mouse pad' in l:
        return 'Mice and mats'
    if 'block' in l:
        return 'Water loop: blocks'
    if 'radiator' in l:
        return 'Water loop: radiators'
    if 'pump' in l or 'reservoir' in l:
        return 'Water loop: pumps and reservoirs'
    if 'fitting' in l or 'tubing' in l or 'coolant' in l or re.search(r'\btubes?\b', l) or 'fluid' in l:
        return 'Water loop: fittings, tubes, coolant'
    if 'fan' in l:
        return 'Case fans'
    if 'psu' in l or 'power suppl' in l:
        return 'Power supplies'
    if 'cable' in l:
        return 'Cables'
    if 'air cooler' in l or 'cpu cooler' in l or l.strip() in ('coolers', 'cooler'):
        return 'Processor coolers, air'
    if 'keyboard' in l:
        return 'Keyboards'
    if 'mouse' in l or 'mice' in l:
        return 'Mice and mats'
    if 'headset' in l:
        return 'Headsets'
    if 'monitor' in l:
        return 'Monitors'
    return None


def split_items(s):
    # commas and ampersands outside brackets
    out, depth, cur = [], 0, ''
    for i, ch in enumerate(s):
        if ch == '(':
            depth += 1
        if ch == ')':
            depth -= 1
        if ch in ',&' and depth <= 0:
            out.append(cur)
            cur = ''
            continue
        cur += ch
    out.append(cur)
    res = []
    for x in out:
        for y in re.split(r' and (?=[A-Z]|be quiet)', x):
            y = y.strip().rstrip('.').strip()
            y = re.sub(r'^and ', '', y)
            if y:
                res.append(y)
    return res


found = collections.defaultdict(list)   # cat -> [(item, date)]
HEAD = [
    ('Processor coolers, air', r'(cpu )?air coolers?|coolers|cpu coolers?( \(air\))?'),
    ('All-in-one water coolers', r'(all.in.one |aio )?(liquid|water) coolers?|aio (cpu )?(water )?coolers?|cpu coolers \(aio\)|aios?'),
    ('Case fans', r'(case )?fans'),
    ('Power supplies', r'psus?|power suppl(y|ies)'),
    ('Keyboards', r'keyboards?'),
    ('Mice and mats', r'mice|mouse ?(pads|mats)|mousepads'),
    ('Headsets', r'headsets?'),
    ('Monitors', r'monitors?'),
    ('Peripherals', r'peripherals'),
    ('Water loop: radiators', r'radiators?'),
    ('Water loop: blocks', r'((cpu|gpu) )?(water ?)?blocks'),
    ('Water loop: pumps and reservoirs', r'(pumps?( and| &)? )?reservoirs?|pumps?'),
    ('Water loop: fittings, tubes, coolant', r'fittings|tubing|coolants?'),
    ('Water loop: water-cooled cards', r'water.?cooled gpus?'),
]
STOP = r'(motherboards?|cases?|gpus?|graphics cards?|cpus?|processors?|ram|memory|storage|ssds?|hdds?|parts|bug fixes|misc|miscellaneous|changes|full patch notes|patch notes|stay up to date|highlights|full (list of )?parts( list)?|general|career)'


def head_of(s):
    t = s.strip().rstrip(':').strip().lower()
    for c, rx in HEAD:
        if re.fullmatch(rx, t):
            return c
    if re.fullmatch(STOP, t):
        return 'STOP'
    return None


def put(c, item, date):
    item = item.strip().lstrip('-*● ').strip().rstrip('.').strip()
    if not item or item.startswith('http') or item.startswith('<'):
        return
    if c == 'Processor coolers, air' and re.search(r'liquid|aio|h\d{2,3}i', item, re.I):
        c = 'All-in-one water coolers'
    if item in ('Periphera', 'Corsair Hydro X Series custom cooling', 'PC Building Simulator Soundtrack x YouTube', 'CORSAIR Hydro X') or ' & TORQ ' in item:
        return
    item = item.replace('BenQ BenQ', 'BenQ').replace('|', '/')
    if re.search(r'water block|cpu block|eisblock', item, re.I) and c != 'Water loop: water-cooled cards':
        c = 'Water loop: blocks'
    elif re.search(r'radiator', item, re.I):
        c = 'Water loop: radiators'
    elif re.search(r'pump|reservoir', item, re.I):
        c = 'Water loop: pumps and reservoirs'
    elif re.search(r'\bfittings?\b', item, re.I):
        c = 'Water loop: fittings, tubes, coolant'
    found[c].append((item, date))


for p in posts:
    head = p.split('\n', 1)[0]
    date = head[:10]
    lines = p.split('\n')[1:]
    block = None
    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        m = re.match(r'^[-●]?\s*New\s+([^:]+):\s*(.+)$', s)
        if m:
            c = cat_of(m.group(1))
            if c:
                for it in split_items(m.group(2)):
                    put(c, it, date)
            block = None
            continue
        h = head_of(s)
        if h == 'STOP':
            block = None
            continue
        if h:
            block = h
            continue
        m = re.match(r'^-?\s*(.+?)\s*\((Case Fans?|PSU|Power Supply|CPU Cooler|Air Cooler|AIO|Liquid Cooler|Radiator|Reservoir|Keyboard|Mouse|Monitor|Headset|Water Block|GPU Block)\)\s*$', s)
        if m and ' + ' not in s:
            c = cat_of(m.group(2))
            if c:
                put(c, m.group(1), date)
            continue
        if block:
            if len(s) > 90 or s.endswith(('!', '?', ':')) or re.match(r'^(hello|the |we |this |that |as |and |here|what|let )', s, re.I) or s.endswith('----'):
                block = None
                continue
            put(block, s, date)


def merge(L):
    out = []
    for it, d in L:
        if re.match(r'^80\+', it) or re.match(r'^\d{3}(\s*\(\d+\))?$', it):
            if out:
                out[-1] = (out[-1][0] + ', ' + it, out[-1][1])
                continue
        out.append((it, d))
    seen = {}
    for it, d in out:
        k = re.sub(r'\s*\(\d+\)\s*$', '', it).lower().replace('®', '').replace('™', '')
        k = re.sub(r'[^a-z0-9]+', '', k)
        if k not in seen or (re.search(r'\(\d+\)\s*$', it) and not re.search(r'\(\d+\)\s*$', seen[k][0])):
            seen[k] = (it, d)
    return list(seen.values())


tot = 0
for c in list(found):
    found[c] = merge(found[c])
found.pop('Water loop: water-cooled cards', None)
found.pop('Peripherals', None)
ORDER = ['Processor coolers, air', 'All-in-one water coolers', 'Case fans', 'Power supplies', 'Water loop: blocks', 'Water loop: radiators', 'Water loop: pumps and reservoirs', 'Water loop: fittings, tubes, coolant', 'Keyboards', 'Mice and mats', 'Headsets', 'Monitors']
out = []
for c in ORDER:
    L = sorted(found.get(c, []), key=lambda t: t[0].lower())
    tot += len(L)
    out.append(f"- *{c}* ({len(L)}): " + ", ".join(a for a, d in L))
open(r'D:\Omar Games\games\008-pc-building-simulator\_work\tmp\smalllist.md', 'w', encoding='utf-8').write('\n'.join(out))
print('total', tot, len(' '.join(out).split()), 'words')
