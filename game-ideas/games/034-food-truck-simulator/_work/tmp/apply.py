import sys, io
sys.stdout.reconfigure(encoding='utf-8')
spec = open(sys.argv[1], encoding='utf-8').read().replace('\r\n', '\n')
files = {}
done = 0; bad = []
for block in spec.split('\n@@@END')[:-1]:
    block = block.lstrip('\n')
    head, rest = block.split('\n@@@OLD\n', 1)
    old, new = rest.split('\n@@@NEW\n', 1)
    f = head.split('@@@FILE ', 1)[1].strip()
    if f not in files:
        files[f] = open(f, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    n = files[f].count(old)
    if n != 1:
        bad.append((f, n, old[:90]))
        continue
    files[f] = files[f].replace(old, new); done += 1
for f, t in files.items():
    open(f, 'w', encoding='utf-8', newline='').write(t.replace('\n', '\r\n'))
print('applied', done, 'failed', len(bad))
for b in bad: print(b)
