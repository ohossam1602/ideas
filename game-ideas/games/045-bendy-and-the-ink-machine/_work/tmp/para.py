import json, re, glob, random, sys
rv = {}
for l in open('_work/reviews/raw.jsonl', encoding='utf-8'):
    r = json.loads(l); rv[r['n']] = re.sub(r'\s+', ' ', r['text'])
sys.stdout.reconfigure(encoding='utf-8')
items = []
for f in sorted(glob.glob('0*.md') + glob.glob('1[01]*.md')):
    for ln, line in enumerate(open(f, encoding='utf-8'), 1):
        for m in re.finditer(r'\((?:review )?([NP]\d{1,4})\)', line):
            before = line[max(0, m.start() - 110):m.start()]
            if '"' in before[-60:] or '“' in before[-60:]:
                continue
            i = m.group(1)
            if i in rv and re.match(r'[\x00-\x7f’]+$', rv[i][:200]):
                items.append((f, ln, i, before))
random.seed(45)
for f, ln, i, before in random.sample(items, min(9, len(items))):
    print('%s:%d %s CLAIM: ...%s' % (f[:2], ln, i, before[-100:]))
    print('     REVIEW:', rv[i][:330])
print('paraphrase citations in English:', len(items))
