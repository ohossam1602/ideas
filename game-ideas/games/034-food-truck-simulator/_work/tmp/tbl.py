import glob, sys, re
sys.stdout.reconfigure(encoding='utf-8')
bad = 0
for f in sorted(glob.glob('[01]*.md')) + ['images/index.md']:
    raw = open(f, 'rb').read()
    lf = raw.count(b'\n'); crlf = raw.count(b'\r\n')
    if lf != crlf: print('MIXED endings', f, lf, crlf); bad += 1
    lines = raw.decode('utf-8').replace('\r\n', '\n').split('\n')
    ncol = None
    for i, l in enumerate(lines, 1):
        if l.startswith('|'):
            c = len(re.findall(r'(?<!\\)\|', l)) - 1
            if ncol is None: ncol = c
            elif c != ncol: print('columns', f, i, c, 'expected', ncol, l[:100]); bad += 1
            if not l.rstrip().endswith('|'): print('no end pipe', f, i, l[-60:]); bad += 1
        else:
            ncol = None
print('problems', bad)
