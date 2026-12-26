def fix(p,a,b,c=1):
    s=open(p,encoding='utf-8').read()
    n=s.count(a); assert n==c,(p,a,n)
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
fix('../images/index.md','No usable picture was found of the levels Paintenance Tunnels, Unrefinery and Gravity Drive, nor of',
    'No usable picture was found of the levels Paintenance Tunnels, Unrefinery and Gravity Drive, none that is surely of Section 8, Rust-Station East or Caduceus, nor of')
fix('../12-sources.md','Pictures of three levels (Paintenance Tunnels, Unrefinery, Gravity Drive), of the main menu,',
    'Pictures of three levels (Paintenance Tunnels, Unrefinery, Gravity Drive) and sure ones of Section 8, Rust-Station East and Caduceus, of the main menu,')
