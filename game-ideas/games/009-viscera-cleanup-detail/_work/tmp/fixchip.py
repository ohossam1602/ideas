def fix(p,a,b,c=1):
    s=open(p,encoding='utf-8').read()
    n=s.count(a); assert n==c,(p,a,n)
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
fix('../05-story-and-characters.md','**The dead have names,** and every one has a name chip (428 in all, 02).','**The dead have names,** and nearly every one has a name chip (428 in all; The Vulcan Affair alone has none, 02).')
fix('../02-content.md','**Name chips (P.I.D.):** one for every dead person (428 in all, see the table of dead, casings and holes);','**Name chips (P.I.D.):** one for every dead person except in The Vulcan Affair, whose dead have none (428 in all, see the table of dead, casings and holes);')
fix('../01-gameplay.md','One lies beside every body that is mostly whole (Steam guide 332986059)','One lies beside every body that is mostly whole, except in The Vulcan Affair (Steam guide 332986059)')
