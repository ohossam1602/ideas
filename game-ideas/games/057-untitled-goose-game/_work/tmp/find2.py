import sys, glob, re
pats = sys.argv[1:]
files = glob.glob('pages/*.txt')
texts = {f: ' '.join(open(f, encoding='utf-8', errors='replace').read().split()) for f in files}
for p in pats:
    hits = []
    for f, t in texts.items():
        m = re.search(p, t, re.I)
        if m:
            hits.append((f[6:46], t[max(0, m.start()-90): m.end()+90]))
    print('#####', p, '->', len(hits), 'files')
    for f, c in hits[:2]:
        print(('   [%s] %s' % (f, c)).encode('ascii','replace').decode())
