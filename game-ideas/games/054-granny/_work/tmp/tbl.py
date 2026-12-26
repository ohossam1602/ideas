import glob, re
bad = 0
for f in sorted(glob.glob('[01]*.md')):
    lines = open(f, encoding='utf-8').read().split('\n')
    ncols = None
    for i, l in enumerate(lines, 1):
        if l.startswith('|'):
            c = len(re.sub(r'`[^`]*`', 'x', l).split('|')) - 2
            if ncols is None:
                ncols = c
            elif c != ncols:
                print(f, i, c, 'expected', ncols, l[:90]); bad += 1
        else:
            ncols = None
print('bad rows', bad)
