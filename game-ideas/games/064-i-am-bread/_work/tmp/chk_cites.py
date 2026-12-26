import json, re, sys
base = 'D:/Omar Games/games/064-i-am-bread/'
rev = {}
for l in open(base + '_work/reviews/raw.jsonl', encoding='utf-8'):
    r = json.loads(l); rev[r['n']] = r
STOP = set('about after again their there which would could where other these those while being game bread player review slice level steam with that from have this were more than some also them then they only when what into over such each been very much'.split())
for f in sys.argv[1:]:
    lines = open(base + f, encoding='utf-8').read().split('\n')
    for i, line in enumerate(lines, 1):
        for m in re.finditer(r'\b([PN][0-9]{1,4})\b', line):
            rid = m.group(1)
            claim = line[max(0, m.start() - 170):m.start()].strip()
            r = rev.get(rid)
            if not r:
                print(f'{f[:2]}:{i} {rid} MISSING'); continue
            t = r['text'].replace('\n', ' ')
            keys = {w for w in re.findall(r'[a-z]{4,}', claim.lower()) if w not in STOP}
            sents = re.split(r'(?<=[.!?。！？])\s+', t)
            best = max(sents, key=lambda s: sum(k in s.lower() for k in keys)) if keys else sents[0]
            score = sum(k in best.lower() for k in keys)
            snip = best if score else t
            print(f'{f[:2]}:{i} {rid}[{r["language"][:3]} {r["hours_total"]}h] C: {claim[-150:]} || R: {snip[:230]}')
