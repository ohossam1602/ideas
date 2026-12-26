# usage: python -I find.py REGEX [negative|positive|all] [max_hits] [context_chars] ; prints review number and context
import sys, json, re, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
rx = re.compile(sys.argv[1], re.I)
kind = sys.argv[2] if len(sys.argv) > 2 else 'all'
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 25
ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 110
n = 0
nums = []
for l in open(__import__('os').path.join(__import__('os').path.dirname(__file__), '..', 'reviews', 'raw.jsonl'), encoding='utf-8'):
    r = json.loads(l)
    if kind != 'all' and r['kind'] != kind:
        continue
    t = r['text']
    m = rx.search(t)
    if not m:
        continue
    nums.append(r['n'])
    if n < mx:
        a = max(0, m.start() - ctx); b = min(len(t), m.end() + ctx)
        print(r['n'] + ': ' + ' '.join(t[a:b].split()))
    n += 1
print('TOTAL', n, ' '.join(nums[:150]))
