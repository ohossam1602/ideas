def fix(p,a,b,c=1):
    s=open(p,encoding='utf-8').read()
    n=s.count(a); assert n==c,(p,a,n)
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
fix('../02-content.md','a single copper-floored corridor, side branches round the incinerator (G2)','a main hallway with branches, a passage with a copper floor, the incinerator with an alcove behind it (G2)')
