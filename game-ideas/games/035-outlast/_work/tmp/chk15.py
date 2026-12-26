import re,glob
for p in sorted(glob.glob('[01]*.md'))+['images/index.md']:
    t=open(p,encoding='utf-8').read()
    for m in re.finditer(r'["“]([^"“”\n]{200,})["”]',t):
        s=m.group(1)
        print(p, len(s), len(re.findall(r'[.!?](\s|$)',s)), s[:120])
print('done')
