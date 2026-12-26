"""usage: edit.py edits.txt  -- blocks: @@file / <<< old / === / new >>>"""
import sys, re
root = 'D:/Omar Games/games/056-tonnix-gallery-heist/'
spec = open(sys.argv[1], encoding='utf-8').read()
cache = {}
ok = True
for block in re.split(r'^@@', spec, flags=re.M)[1:]:
    name, rest = block.split('\n', 1)
    name = name.strip()
    if name not in cache:
        cache[name] = open(root + name, encoding='utf-8').read()
    for old, new in re.findall(r'^<<<\n(.*?)\n===\n(.*?)\n>>>$', rest, flags=re.M | re.S):
        n = cache[name].count(old)
        if n != 1:
            print('PROBLEM', name, n, 'x:', old[:90]); ok = False
            continue
        cache[name] = cache[name].replace(old, new)
if ok:
    for name, text in cache.items():
        open(root + name, 'w', encoding='utf-8', newline='\n').write(text)
    print('written:', ', '.join(cache))
else:
    print('nothing written')
