import json, re, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
d = json.load(open(r'D:\Omar Games\games\008-pc-building-simulator\_work\tmp\parts.json', encoding='utf-8'))


def game(k):
    return [x for x in d[k].values() if not x.get('isHEMPart')]


def clean(s):
    return re.sub(r'\s+', ' ', s.replace('|', '/')).strip()


def short(maker, name):
    n = clean(name)
    if n.lower().startswith(maker.lower() + ' '):
        n = n[len(maker) + 1:]
    return n


def key(x):
    return (x['level'], x['price'], x['fullName'])


def by_maker(items):
    m = collections.defaultdict(list)
    for x in items:
        m[x['manufacturer']].append(x)
    return sorted(m.items(), key=lambda kv: (-len(kv[1]), kv[0]))


def tag(x):
    return f"({x['level']}; {x['price']})" if x.get('price') else "(menu only)"


out = []

# processors, graphics cards, mainboards: one entry each
for k, title in (('cpus', 'Processors'), ('gpus', 'Graphics cards'), ('mobos', 'Mainboards')):
    items = game(k)
    out.append(f"**{title} ({len(items)})**")
    for maker, L in by_maker(items):
        ent = []
        for x in sorted(L, key=key):
            n = short(maker, x['partName'])
            if k == 'gpus':
                n = re.sub(r'\b(GeForce|Radeon) ', '', n)
            ent.append(f"{n} {tag(x)}")
        out.append(f"- *{maker}* ({len(L)}): " + ", ".join(ent))
    out.append("")

# memory: one line per maker, series with all its variants
items = game('rams')
out.append(f"**Memory ({len(items)}; size in GB / MHz)**")
for maker, L in by_maker(items):
    series = collections.defaultdict(list)
    for x in L:
        series[clean(x['partName'])].append(x)
    parts = []
    for s, V in sorted(series.items(), key=lambda kv: (min(v['level'] for v in kv[1]), kv[0])):
        lv = collections.defaultdict(list)
        for v in sorted(V, key=lambda v: (v['level'], v['totalSizeGB'], v['frequency'])):
            lv[v['level']].append(f"{v['totalSizeGB']}/{v['frequency']} {v['price']}")
        parts.append(f"{s}: " + "; ".join(f"L{l}: " + ", ".join(e) for l, e in sorted(lv.items())))
    out.append(f"- *{maker}* ({len(L)}): " + " // ".join(parts))
out.append("")

# cases: colour variants in brackets drawn together when level and price are equal
items = game('pcCases')
out.append(f"**Cases ({len(items)}; colour and window variants drawn together)**")
for maker, L in by_maker(items):
    grp = collections.OrderedDict()
    for x in sorted(L, key=key):
        n = short(maker, x['partName'])
        m = re.match(r'^(.*?)\s*\(([^()]*)\)\s*(.*)$', n)
        if m:
            base, var = clean(m.group(1) + ' ' + m.group(3)), m.group(2)
        else:
            base, var = n, ''
        grp.setdefault((base, x['level'], x['price']), []).append(var)
    ent = []
    for (base, l, p), V in grp.items():
        vs = [v for v in V if v]
        plain = len(V) - len(vs)
        t = base
        if vs:
            t += " [" + ", ".join(vs) + (" + plain" if plain else "") + "]"
        elif len(V) > 1:
            t += f" x{len(V)}"
        ent.append(f"{t} ({l}; {p})" if p else f"{t} (menu only)")
    out.append(f"- *{maker}* ({len(L)}): " + ", ".join(ent))
out.append("")

# drives: capacities drawn together per series
items = game('storages')
out.append(f"**Drives ({len(items)}; capacity with level and price)**")
for typ, label in (('HDD', 'Hard disks'), ('SSD', 'Solid state drives (SATA)'), ('M2', 'M.2 drives')):
    T = [x for x in items if x['type'] == typ]
    series = collections.OrderedDict()
    for x in sorted(T, key=lambda x: (x['level'], x['manufacturer'], x['sizeGB'])):
        n = clean(x['partName'])
        m = re.search(r'\b(\d+(?:\.\d+)?)\s?(GB|TB)\b', n)
        cap = (m.group(1) + m.group(2)) if m else f"{x['sizeGB']}GB"
        base = clean(n[:m.start()] + ' ' + n[m.end():]) if m else n
        series.setdefault((x['manufacturer'], base), []).append(f"{cap} ({x['level']}; {x['price']})")
    out.append(f"- *{label}* ({len(T)}): " + " // ".join(
        f"{mk} {b}: " + ", ".join(v) for (mk, b), v in series.items()))

txt = "\n".join(out)
open(r'D:\Omar Games\games\008-pc-building-simulator\_work\tmp\partlist.md', 'w', encoding='utf-8').write(txt)
print(len(txt.split()), 'words', len(txt), 'chars')
# proof that nothing was lost
n = sum(len(game(k)) for k in ('cpus', 'gpus', 'mobos', 'rams', 'pcCases', 'storages'))
print('parts in data', n)
