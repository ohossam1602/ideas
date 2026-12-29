import json,re,sys
H='/home/claude/run/game-ideas/games/089-green-hell/_work/tmp/r2/'
R={r['n']:r for r in json.load(open(H+'all.json'))}; C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(H+f):
        n,c=l.rstrip('\n').split('\t'); C[n]=c.split()
m=int(sys.argv[1])
for n in sys.argv[2:]:
    t=re.sub(r'\s+',' ',R[n]['text']); t=re.sub(r'\[/?[a-z0-9*]+\]','',t)
    print(f"\n{n} {R[n]['date'][2:7]} [{' '.join(x for x in C[n] if x[0]!='+')} / {' '.join(x[1:] for x in C[n] if x[0]=='+')}] {t[:m]}{'...' if len(t)>m else ''}")
