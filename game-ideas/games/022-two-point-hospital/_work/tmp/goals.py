import io, sys, glob, re

sys.stdout.reconfigure(encoding='utf-8')
root = sys.argv[1]
want = sys.argv[2:]
for f in sorted(glob.glob(root + '/_work/pages/web-archive-org-web-20*-https-segmentnext-com-*.txt')):
    name = re.sub(r'.*segmentnext-com-', '', f.replace('\\', '/'))[:-10]
    if want and not any(w in name for w in want):
        continue
    lines = io.open(f, encoding='utf-8').read().splitlines()
    out, on = [], False
    for l in lines:
        s = l.strip()
        if s.startswith('## ') and ('Objective' in s or 'Star' in s):
            on = True
            continue
        if on and s.startswith('## '):
            break
        if on and s:
            out.append(s)
    text = ' '.join(out)
    text = re.sub(r'\s+', ' ', text)
    print('=== ' + name + ' (' + str(len(text)) + ')')
    print(text[:1200])
