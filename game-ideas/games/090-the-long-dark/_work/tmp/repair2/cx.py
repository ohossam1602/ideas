import sys,re
exec(open('/home/claude/run/game-ideas/games/090-the-long-dark/_work/tmp/repair2/ws.py').read())
# args: n~regex~width
for a in sys.argv[1:]:
    n,rx,w=a.split('~');w=int(w);r=R[n];print(f"=== {n} {r['date'][:10]} {r['language']} [{' '.join(sorted(C[n]))}]")
    for m in list(re.finditer(rx,r['text'],re.I))[:3]: print('   …',re.sub(r'\s+',' ',r['text'][max(0,m.start()-w):m.end()+w]))
