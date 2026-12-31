import json,re,sys
from collections import Counter
B='/home/claude/gmwork/games/066-surgeon-simulator/_work/'
R={r['n']:r for r in map(json.loads,open(B+'reviews/raw.jsonl')) if r['n']}
T={}
for l in open(B+'tags.txt'):
    m=re.match(r'([NP]\d+) (.*)',l.strip())
    if m: T[m[1]]=set(m[2].split())
def cnt(side):
    c=Counter()
    for n,t in T.items():
        if n[0]==side:
            for x in t: c[x]+=1
    return c
if __name__=='__main__':
    print(cnt('N').most_common()); print(cnt('P').most_common())
    print(len(R))
