import re,glob,json
seen=open('/home/claude/gmwork/games/099-the-witness/_work/notes.md').read()
R={json.loads(l)['n']:json.loads(l) for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl')}
import collections
D=collections.defaultdict(list)
for f in sorted(glob.glob('/home/claude/gmwork/games/099-the-witness/[01]*.md')):
    for i,l in enumerate(open(f),1):
        for m in re.findall(r'\b[NP]\d+\b',l):
            if m in R: D[m].append((f.split('/')[-1][:2],i,l.strip()[:170]))
want='N10 N82 N91 N95 N104 N115 N137 N139 N142 N222 N311 N321 N330 N553 N620 N680 N737 N746 N956 P20 P53 P70 P142 P153 P246 P264 P286 P303 P553 P584 P653 P657 P742 P744 P816 P835 P862 P888 P989'.split()
for w in want:
    if w in D and len(R[w]['text'])<2200:
        print('\n',w,D[w][:3]);print('  ',R[w]['text'].replace('\n',' ')[:650])
