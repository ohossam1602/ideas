import json,re
R=[json.loads(l) for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl')]
D={d['n']:d for d in R}
t=open('/home/claude/gmwork/games/099-the-witness/_work/notes.md').read()
ids=[]
for m in re.finditer(r'Whole[^:\n]*: ([NP\d ]+)',t): ids+=m.group(1).split()
print(len(ids), sum(len(D[i]['text']) for i in ids))
print(sum(len(d['text']) for d in R))
h={}
for a in ['negative','positive']:
    import glob
    for f in sorted(glob.glob(f'/home/claude/gmwork/games/099-the-witness/_work/reviews/{a}-*.txt')):
        s=open(f).read(); ns=re.findall(r'\b([NP]\d+)\b',s); print(f[-15:],ns[0],ns[-1])
big=[d['n'] for d in R if len(d['text'])>1500 and d['n'] not in ids]
print(len(big),sum(len(D[i]['text']) for i in big))
open('/home/claude/gmwork/games/099-the-witness/_work/tmp/ids.txt','w').write(' '.join(ids))
