def fix(p,a,b,c=1):
    s=open(p,encoding='utf-8').read()
    n=s.count(a); assert n==c,(p,a,n)
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
fix('../03-progression-and-economy.md','Some players find that "oddly refreshing" (P740), others miss a reason to go on (09, point 10).',
    'Some players find that "oddly refreshing" (P740), others miss a reason to go on (09, point 10). No daily tasks, login rewards or seasons turn up in patch notes or reviews; the only grind is in the long counting achievements (02).')
