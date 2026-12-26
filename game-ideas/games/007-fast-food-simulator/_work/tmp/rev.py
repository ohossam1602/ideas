import json, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
R = [json.loads(l) for l in open('D:/Omar Games/games/007-fast-food-simulator/_work/reviews/raw.jsonl', encoding='utf-8') if l.strip()]
by = {r['n']: r for r in R}
args = sys.argv[1:]
width = 500
if '--w' in args:
    i = args.index('--w'); width = int(args[i+1]); del args[i:i+2]
kind = None
if '--neg' in args: kind = 'negative'; args.remove('--neg')
if '--pos' in args: kind = 'positive'; args.remove('--pos')
def show(r, m=None):
    t = ' '.join(r['text'].split())
    if m is not None and len(t) > width:
        a = max(0, m.start() - width//3); t = ('...' if a else '') + t[a:a+width] + '...'
    else:
        t = t[:width]
    print(f"{r['n']} {r['date']} {r['language']} h={r['helpful']} {r['hours_then']}h: {t}")
if args and args[0] == '--ids':
    for n in args[1].split(','):
        if n in by: show(by[n])
        else: print(n, 'NOT FOUND')
elif args:
    pat = re.compile(args[0], re.I)
    c = 0
    for r in R:
        if kind and r['kind'] != kind: continue
        t = ' '.join(r['text'].split())
        m = pat.search(t)
        if m: c += 1; show(r, m)
    print('TOTAL', c)
