import json, re, glob, sys
rv = {}
for l in open('_work/reviews/raw.jsonl', encoding='utf-8'):
    r = json.loads(l); rv[r['n']] = r
sys.stdout.reconfigure(encoding='utf-8')
seen = set()
for f in sorted(glob.glob('0*.md') + glob.glob('1[01]*.md')):
    for ln, line in enumerate(open(f, encoding='utf-8'), 1):
        for m in re.finditer(r'(\d+(?:[.,]\d+)?)[ -]?(hours?|minutes?|dollars?|euros?|rubles?|seconds?|times)\b[^|()]{0,60}\((?:review |reviews )?([NP]\d{1,4})', line):
            num, unit, i = m.group(1), m.group(2), m.group(3)
            if i not in rv or (num, i) in seen:
                continue
            seen.add((num, i))
            t = re.sub(r'\s+', ' ', rv[i]['text'])
            hit = re.search(re.escape(num).replace(r'\.', r'[.,]'), t)
            if not hit:
                print('%s:%d %s %s [%s] not as digits: %s | hours %s/%s' % (f, ln, num, unit, i, line[max(0, m.start()-30):m.end()][:110], rv[i]['hours_then'], rv[i]['hours_total']))
