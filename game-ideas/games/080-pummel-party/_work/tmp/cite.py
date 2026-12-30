# prints each sentence/cell of a manual file beside the reviews it cites
import json,re,sys
G='/home/claude/gmwork/games/080-pummel-party/'
L={r['n']:r for r in map(json.loads,open(G+'_work/reviews/raw.jsonl'))}
import os
W=int(os.environ.get('W','700'))
seen={}
for f in sys.argv[1:]:
    ns=set()
    for i,l in enumerate(open(G+f),1):
        c=re.findall(r'\b([NP]\d{1,3})\b',l)
        for n in c: ns.add(n)
    print(f,len(ns),sum(len(L[n]['text']) for n in ns if n in L), [n for n in ns if n not in L])
