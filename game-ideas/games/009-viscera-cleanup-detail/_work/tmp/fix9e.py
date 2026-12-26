def fix(p,a,b,c=1):
    s=open(p,encoding='utf-8').read()
    n=s.count(a); assert n==c,(p,a,n)
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
fix('../10-similar-games.md','| Knowing what is left | PowerWash Simulator, House Flipper | the sniffer only |','| Knowing what is left | Crime Scene Cleaner (hints on by default) | the sniffer only |')
