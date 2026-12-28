import re,glob,collections
txt=''.join(open(f,encoding='utf-8').read()+'\n' for f in sorted(glob.glob('_work/tmp/full/*.txt')))
ids=set(re.findall(r'^\[([NP]\d+)\|',txt,re.M))
c=collections.Counter()
for f in sorted(glob.glob('[01]*.md')):
    t=open(f).read(); L=re.findall(r'\b([NP]\d{1,3})\b',t); c.update(L)
    print(f,len(L),'bad:',[x for x in set(L) if x not in ids])
print(len(c))
