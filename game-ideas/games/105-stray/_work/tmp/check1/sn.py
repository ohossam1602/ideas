import json,sys,re
B='/home/claude/run/game-ideas/games/105-stray/_work/tmp/check1/'; H=B+'g/_work/tmp/r2/'
R={r['n']:r for r in json.load(open(H+'all.json'))}; C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(H+f): n,c=l.rstrip('\n').split('\t'); C[n]=c
# args: N rx N rx ... ; rx '-' prints whole up to 700
a=sys.argv[1:]
for n,rx in zip(a[::2],a[1::2]):
    t=re.sub(r'\s+',' ',R[n]['text'])
    if rx=='-': s=t[:900]
    else: s=' // '.join(t[max(0,m.start()-160):m.end()+160] for m in list(re.finditer(rx,t,re.I))[:3])
    print(f"[{n}] ({C[n]}) {R[n]['language']} {R[n]['date'][:7]}: {s}\n")
