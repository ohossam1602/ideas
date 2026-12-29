import sys,re
b='/home/claude/run/game-ideas/games/090-the-long-dark/_work/pages/'
for part in re.split(r'^@@ ',sys.stdin.read(),flags=re.M)[1:]:
    h,t=part.split('\n',1); n,u=[x.strip() for x in h.split('|',1)]
    open(b+n+'.txt','w').write(f'ADDRESS: {u}\nREAD ON: 2026-12-29 (as given back by WebFetch, not the raw page)\n{t.strip()}\n'); print(n,len(t.split()))
