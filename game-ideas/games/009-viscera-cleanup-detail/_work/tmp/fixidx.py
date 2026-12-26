p='../images/index.md'
s=open(p,encoding='utf-8').read()
def r(a,b,c=1):
    global s
    n=s.count(a); assert n==c,(a,n); s=s.replace(a,b)
r('For study only: never use these in a game, a shop page or anything public.\n',
  'For study only: never use these in a game, a shop page or anything public.\n\nNo usable picture was found of the levels Paintenance Tunnels, Unrefinery and Gravity Drive, nor of the main menu, the choice of level, the vending machine, the pocket computer or the report forms. Where a level or place is marked "guess", the source page did not name it.\n')
r('| 097-waste-disposal-wet-floor-sign.jpg | detail |','| 097-waste-disposal-wet-floor-sign.jpg | place |')
open(p,'w',encoding='utf-8',newline='\n').write(s)
