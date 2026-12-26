import json, sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
rows = {}
for line in open('D:/Omar Games/games/059-goat-simulator/_work/reviews/raw.jsonl', encoding='utf-8'):
    d = json.loads(line)
    rows[d['n']] = d
limit = int(sys.argv[1])
if sys.argv[2] == '-g':
    pat = re.compile(sys.argv[3], re.I)
    c = 0
    for n, d in rows.items():
        m = pat.search(d['text'])
        if m:
            c += 1
            if c <= limit:
                s = max(0, m.start() - 150)
                print('[%s | %s | h%s] %s' % (n, d['date'][:7], d['helpful'], d['text'][s:m.end() + 200].replace('\n', ' ')))
    print('matches:', c)
else:
    for n in sys.argv[2:]:
        d = rows.get(n)
        if d:
            print('[%s | %s | %s | %s h | helpful %s] %s' % (n, d['date'][:7], d['language'], d['hours_then'], d['helpful'], d['text'][:limit]))
