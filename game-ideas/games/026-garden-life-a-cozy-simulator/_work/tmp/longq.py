import re, glob, os, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
base = os.path.join(os.path.dirname(__file__), '..', '..')
for f in sorted(glob.glob(os.path.join(base, '*.md'))) + [os.path.join(base, 'images', 'index.md')]:
    for i, line in enumerate(open(f, encoding='utf-8'), 1):
        parts = line.split('"')
        if len(parts) % 2 == 0:
            print('ODD QUOTE MARKS', os.path.basename(f), i)
        for q in parts[1::2]:
            ends = len(re.findall(r'[.!?…]+(?=\s|$)|[。！？]+', q.replace('e.g.', 'eg').replace('i.e.', 'ie')))
            tail = 0 if re.search(r'[.!?…。！？]["\')*]*$', q.strip()) else 1
            if ends + tail >= 3:
                print(os.path.basename(f), i, ends + tail, q[:200])
