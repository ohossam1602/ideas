def fix(p,a,b,c=1):
    s=open(p,encoding='utf-8').read()
    n=s.count(a); assert n==c,(p,a,n)
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
fix('../04-art-and-look.md','players say "cartoony" (P382) or a palette that leans "on the side of \'fun\'" (P179).','players call it "cartoony" (P382) or speak of a palette that leans "on the side of \'fun\'" (P179).')
fix('../12-sources.md','| Fandom wiki | 403 | complete list of collectibles, level pages |','| Fandom wiki | 403 | level pages, a list of collectibles (the list was then found in G1) |')
fix('../01-gameplay.md','| Sand creature (mine) | its three pits swallow things and janitors and later spit out flesh and slime; can be filled up with sand |','| Sand creature (mine) | its three pits swallow things and janitors and later spit out flesh and slime; can be filled up with sand (the report guide also names a pit monster in Penumbra) |')
