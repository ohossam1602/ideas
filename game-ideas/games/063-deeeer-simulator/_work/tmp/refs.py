import re,glob,os
have={int(os.path.basename(p)[:3]) for p in glob.glob('images/[0-9]*.jpg')}
for f in sorted(glob.glob('[01]*.md')):
    for ln,line in enumerate(open(f,encoding='utf-8'),1):
        # bare three-digit picture numbers (inside brackets or in table cells / lists)
        for m in re.finditer(r'(?<![\w#.,\d$-])(0\d\d|1[0-3]\d)(?![\w\d%-]|,\d|\.\d)',line):
            n=int(m.group(1))
            if n not in have:
                s=max(0,m.start()-45); print(f'{f}:{ln}: {m.group(1)} ...{line[s:m.end()+25].strip()}')
