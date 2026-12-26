import re,glob,os
files=sorted(glob.glob('*.md'))
imgs=sorted(os.listdir('images'))
nums=[i[:3] for i in imgs if i[:3].isdigit()]
txt={f:open(f,encoding='utf-8').read() for f in files}
for n in nums:
    hits=[]
    for f,t in txt.items():
        c=len(re.findall(r'(?<![\d,.$])'+n+r'(?![\d%])',t))
        if c: hits.append(f"{f[:2]}:{c}")
    print(n,[i for i in imgs if i.startswith(n)][0][4:40],' '.join(hits))
