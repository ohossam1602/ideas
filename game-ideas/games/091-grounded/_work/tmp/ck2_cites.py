import json,re,sys,glob,os
R={}
for l in open('/home/user/gmwork/games/091-grounded/_work/reviews/raw.jsonl'):
    r=json.loads(l); R[r['n']]=r
read=set("P427 P498 P735 P415 N684 N858 N750 P971 P654 P944 P693 P930 P680 P560 P390 N630 N941 N895 P834 P691 P170 P159 P55 P42 N10 N230 N210 P611 P573 P490 N525 N190 N221 N115 N113 N725 N987 N901 N931 N557 N642 P978 P840 P844 P347 P337 P467 N742 P742 N883 N939 N541 N297 N852 N590 P625".split())
files=sys.argv[1].split(',')
mx=int(sys.argv[2])
seen=set(open("ck2_seen.txt").read().split()) if os.path.exists("ck2_seen.txt") else set()
for f in files:
    p=glob.glob(f'/home/user/gmwork/games/091-grounded/{f}-*.md')[0]
    for i,l in enumerate(open(p),1):
        c=[x for x in re.findall(r'\b([NP]\d{1,3})\b',l) if x in R and x not in read and x not in seen]
        c=[x for x in dict.fromkeys(c) if len(R[x]['text'])<=mx]
        if c:
            print(f'## {f}:{i} {l.strip()[:420]}')
            for x in c:
                seen.add(x); r=R[x]
                print(f"   {x} ({r['date'][:7]} {r['language']}): {' '.join(r['text'].split())}")
open("ck2_seen.txt","w").write(' '.join(sorted(seen)))
