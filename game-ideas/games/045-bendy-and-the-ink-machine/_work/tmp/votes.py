import json, re, glob, sys
h = {}
for l in open('_work/reviews/raw.jsonl', encoding='utf-8'):
    r = json.loads(l); h[r['n']] = r['helpful']
n = 0; bad = []
for f in sorted(glob.glob('0*.md') + glob.glob('1[01]*.md')):
    for ln, line in enumerate(open(f, encoding='utf-8'), 1):
        for m in re.finditer(r'(\d+) (?:helpful )?votes? \(([NP]\d{1,4})\)|(?<![\d%])(\d{2,3}) \(([NP]\d{1,4})\)|\b([NP]\d{1,4}), (\d+) (?:helpful )?votes?', line):
            if m.group(2): v, i = int(m.group(1)), m.group(2)
            elif m.group(4): v, i = int(m.group(3)), m.group(4)
            else: i, v = m.group(5), int(m.group(6))
            n += 1
            if h.get(i) != v:
                bad.append('%s:%d %s file says %d, review has %s' % (f, ln, i, v, h.get(i)))
print('vote figures checked:', n)
print('\n'.join(bad) or 'all agree')
