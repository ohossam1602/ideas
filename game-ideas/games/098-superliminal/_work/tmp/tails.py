import json,re
R=[json.loads(l) for l in open('/home/user/gmwork/games/098-superliminal/_work/reviews/raw.jsonl')]
W='/home/user/gmwork/games/098-superliminal/_work/'
import glob
cut={}
for f in sorted(glob.glob(W+'reviews/*tive-0*.txt')):
    for l in open(f):
        m=re.match(r'\[([NP]\d+) .*\] ',l)
        k=re.search(r'\[\+(\d+) characters\]\s*$',l)
        if m and k: cut[m[1]]=int(k[1])
big=[];small=[]
for r in R:
    n=r['n']
    if n in cut:
        t=re.sub(r'\s+',' ',r['text'])
        tail=t[-(cut[n]+40):]
        (big if cut[n]>800 else small).append(f"[{n} {r['language'][:4]}] …{tail}")
open(W+'tmp/tails-big.txt','w').write('\n'.join(big))
open(W+'tmp/tails-small.txt','w').write('\n'.join(small))
print(len(big),len(small))
