import io,sys,re,glob
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
for f in sorted(glob.glob('../../*.md')):
    for ln,l in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'"([^"]{20,})"',l):
            s=m.group(1)
            n=len(re.findall(r'[.!?…](?=\s|$)',s.strip()))
            if n>=3: print(f[6:],ln,n,'|',s[:260])
