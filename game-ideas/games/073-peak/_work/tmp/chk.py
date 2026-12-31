# every line changed by the repair that cites a review, beside the cited text (keyword-free, first 900 signs)
import re,json,sys
R={}
for l in open('/home/claude/gmwork/games/073-peak/_work/reviews/raw.jsonl'):
    r=json.loads(l); R[r['n']]=r
src=open(sys.argv[1]).read()
a,b=int(sys.argv[2]),int(sys.argv[3])
for i,l in enumerate(src.split('\n'),1):
    if a<=i<=b: print(i,l)
