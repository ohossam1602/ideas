def fix(p,a,b,c=1):
    s=open(p,encoding='utf-8').read()
    n=s.count(a); assert n==c,(p,a,n)
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
fix('../09-what-players-disliked.md',"(game's own numbers: mop 21, bucket 100 units of dirt; IndieDB mod page, 2026-10-07)","(mop 21, bucket 100 units of dirt, inner numbers as a player's mod page gives them; IndieDB, 2026-10-07)")
fix('../00-overview.md',"**The whole game (20 to 100 hours):**","**The whole game (20 to 100 hours, guess from reviews):**")
