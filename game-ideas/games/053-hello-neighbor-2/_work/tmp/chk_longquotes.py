import re, glob
for f in sorted(glob.glob('*.md')):
    for i, line in enumerate(open(f, encoding='utf-8'), 1):
        for m in re.finditer(r'"([^"]{20,})"', line):
            q = m.group(1)
            n = len(re.findall(r'[.!?](\s|$)', q))
            if n > 2 or len(q.split()) > 45:
                print(f, i, n, len(q.split()), q[:200])
