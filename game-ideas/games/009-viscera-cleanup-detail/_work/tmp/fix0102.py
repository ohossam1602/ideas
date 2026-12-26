def fix(p,a,b,c=1):
    s=open(p,encoding='utf-8').read()
    n=s.count(a); assert n==c,(p,a,n)
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
fix('../01-gameplay.md','| must stand inside the painted zone: the middle of the thing inside, upright (cubes and twelve-sided boxes may lie) |',
    '| must stand inside the painted zone, labelled Crates, Barrel, Nitrogen, Med-Waste or Signs: the middle of the thing inside, upright (cubes and twelve-sided boxes may lie; Japanese wiki) |')
fix('../02-content.md','guns shoot whoever carries things through the blue light walls: load them last; black oil',
    'guns shoot whoever carries things through the blue light walls: load them last; black oil; blood inside the toilets need not be cleaned (Japanese wiki)')
