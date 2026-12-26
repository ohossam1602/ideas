import re
a = open('_work/steam/achievements.md', encoding='utf-8').read().split('\n')
pct = {}
for i, l in enumerate(a):
    if l.startswith('# '):
        name = l[2:].strip()
        for j in range(i+1, min(i+9, len(a))):
            m = re.match(r'^([0-9]+\.[0-9]+)%$', a[j].strip())
            if m: pct[name.lower()] = float(m.group(1)); break
s = open('02-content.md', encoding='utf-8').read()
sec = s[s.find('## 9. All 127'):s.find('## 10. What is missing')]
bad = 0; n = 0
for l in sec.split('\n'):
    c = [x.strip() for x in l.split('|')]
    if len(c) == 5 and re.match(r'^[0-9.]+$', c[3]):
        n += 1
        k = c[1].lower()
        if k not in pct: print('NOT FOUND', c[1], c[3]); bad += 1
        elif abs(pct[k]-float(c[3])) > 0.01: print('DIFF', c[1], c[3], pct[k]); bad += 1
for name, mid, val in re.findall(r"([A-Z][\w' \-]+?) \(([^()]*?)([0-9]+\.[0-9]) %", sec):
    n += 1
    k = name.strip().lower()
    if k not in pct: print('NOT FOUND inline', name, val)
    elif abs(pct[k]-float(val)) > 0.01: print("DIFF inline", name, val, pct[k]); bad += 1
print('checked', n, 'bad', bad, 'names in steam list', len(pct))
