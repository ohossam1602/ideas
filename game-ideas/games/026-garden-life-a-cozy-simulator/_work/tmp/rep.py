import sys, io
# usage: rep.py FILE PAIRSFILE ; pairs file: blocks <<<\nold\n===\nnew\n>>>
f, p = sys.argv[1], sys.argv[2]
s = open(f, encoding='utf-8').read()
blocks = open(p, encoding='utf-8').read().split('>>>\n')
for b in blocks:
    b = b.strip('\n')
    if not b.startswith('<<<'):
        continue
    old, new = b[4:].split('\n===\n', 1)
    n = s.count(old)
    if n != 1:
        print('SKIPPED (found %d): %s' % (n, old[:90])); continue
    s = s.replace(old, new)
    print('ok: %s' % old[:60])
open(f, 'w', encoding='utf-8', newline='\n').write(s)
