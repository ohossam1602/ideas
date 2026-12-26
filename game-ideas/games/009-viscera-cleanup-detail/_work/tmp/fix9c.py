def fix(p,a,b,c=1):
    s=open(p,encoding='utf-8').read()
    n=s.count(a); assert n==c,(p,a,n)
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
fix('../10-similar-games.md','short shifts with an end, and tools that make an old problem easy but open a new one.','short shifts with an end, and upgrades that let the player take on bigger and harder ships (store page).')
fix('../10-similar-games.md','Everything the first one did badly is done well here, so a new game cannot win on comfort alone.','Much of what players dislike in VCD is answered here, so a new game cannot win on comfort alone.')
