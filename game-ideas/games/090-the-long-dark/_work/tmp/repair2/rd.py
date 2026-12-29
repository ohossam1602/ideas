import sys
exec(open('/home/claude/run/game-ideas/games/090-the-long-dark/_work/tmp/repair2/ws.py').read())
mx=int(sys.argv[1])
for n in sys.argv[2:]:
    r=R[n];print(f"=== {n} {r['date'][:10]} h{r['hours_then']} {r['language']} [{' '.join(sorted(C[n]))}] len{len(r['text'])}\n{r['text'][:mx]}\n")
