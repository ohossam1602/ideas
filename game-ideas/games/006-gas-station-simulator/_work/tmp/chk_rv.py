import json, re, sys, random
BASE = 'D:/Omar Games/games/006-gas-station-simulator/'
R = {}
for l in open(BASE + '_work/reviews/raw.jsonl', encoding='utf-8'):
    r = json.loads(l)
    R[r['n']] = r


def show(n, width=700, word=None):
    r = R.get(n)
    if not r:
        print(n, 'NOT IN RAW'); return
    t = r['text'].replace('\n', ' ')
    if word:
        m = re.search(word, t, re.I)
        if m:
            t = t[max(0, m.start() - width // 2): m.start() + width // 2]
        else:
            t = t[:width]
    else:
        t = t[:width]
    print(n, r['kind'], r['date'], str(r['hours_then']) + 'h', r['language'], 'helpful', r['helpful'], '|', t)


mode = sys.argv[1]
if mode == 'show':
    w = int(sys.argv[2])
    for n in sys.argv[3:]:
        word = None
        if '=' in n:
            n, word = n.split('=', 1)
        show(n, w, word)
elif mode == 'pick':
    ids = []
    for f in ['08-what-players-liked.md', '09-what-players-disliked.md']:
        s = open(BASE + f, encoding='utf-8').read()
        ids += [(f[:2], x) for x in re.findall(r'\b([PN]\d{1,4})\b', s)]
    random.seed(int(sys.argv[2]))
    u = sorted(set(ids))
    print(len(u), 'cited')
    for f, x in random.sample(u, int(sys.argv[3])):
        print('--- cited in', f)
        show(x, 900)
elif mode == 'grep':
    pat = re.compile(sys.argv[2], re.I)
    kind = sys.argv[3]  # positive / negative / all
    nmax = int(sys.argv[4])
    hits = [r for r in R.values() if (kind == 'all' or r['kind'] == kind) and pat.search(r['text'])]
    print(len(hits), 'hits in', kind, 'of', sum(1 for r in R.values() if kind == 'all' or r['kind'] == kind))
    for r in hits[:nmax]:
        show(r['n'], int(sys.argv[5]) if len(sys.argv) > 5 else 200, sys.argv[2])
