"""Exact replacements with a check that each old text occurs exactly once.
usage: python -I rep.py FILE_WITH_EDITS
The edits file: blocks  '@@ file' / '<<<' old '===' new '>>>'
"""
import sys, io, os, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
base = r'D:/Omar Games/games/045-bendy-and-the-ink-machine/'
txt = open(sys.argv[1], encoding='utf-8').read()
cur = None
ok = bad = 0
for part in re.split(r'(?m)^@@ ', txt)[1:]:
    name, rest = part.split('\n', 1)
    path = base + name.strip()
    data = open(path, encoding='utf-8').read()
    for m in re.finditer(r'(?ms)^<<<\n(.*?)\n===\n(.*?)\n?>>>\n', rest):
        old, new = m.group(1), m.group(2)
        n = data.count(old)
        if n == 1:
            data = data.replace(old, new)
            ok += 1
        else:
            bad += 1
            print('NOT DONE (%d times) in %s: %s' % (n, name, old[:90]))
    open(path, 'w', encoding='utf-8', newline='\n').write(data)
print('done', ok, 'not done', bad)
