import re,glob,sys
sys.path.insert(0,'/home/claude/gmwork/games/094-this-war-of-mine/_work/tmp')
from c1 import R
import collections
D=collections.defaultdict(list)
for f in sorted(glob.glob('/home/claude/gmwork/games/094-this-war-of-mine/[01]*.md')):
    for i,l in enumerate(open(f,encoding='utf8'),1):
        for m in re.finditer(r'\b([NP]\d+)\b',l): D[m.group(1)].append((f.split('/')[-1][:2],i))
print(len(D), sum(len(R[k]['text']) for k in D if k in R), [k for k in D if k not in R])
ks=[k for k in D if k in R and len(R[k]['text'])<=700]
print(len(ks),sum(len(R[k]['text']) for k in ks))
print(' '.join(f"{k}:{len(R[k]['text'])}" for k in sorted(D,key=lambda x:(x[0],int(x[1:]))) if k in R))
