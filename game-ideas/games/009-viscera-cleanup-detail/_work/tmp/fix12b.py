p='../12-sources.md'
s=open(p,encoding='utf-8').read()
def r(a,b,c=1):
    global s
    n=s.count(a); assert n==c,(a,n); s=s.replace(a,b)
r('| Player knowledge | Japanese wiki, TV Tropes, PCGamingWiki, WeMod and Vandal (achievements) |','| Player knowledge | Japanese wiki, TV Tropes, PCGamingWiki, two Steam guides, WeMod and Vandal (achievements) |')
r('| When is one fired? | below 75% (Wikipedia), below 80% (P883) |','| When is one fired? | below 75% (Wikipedia), below 80% (P883, G1) |')
r('| Is Bob found alive, dead or not at all? | "one step behind him" (P116), dies far away (P936); the game itself could not be checked |',
  '| Is Bob found alive, dead or not at all? | "one step behind him" (P116), dies far away (P936), a room that "contains Bob" (G1); the game itself could not be checked |\n| Name chips per level | G1 and G2 agree except Revolutionary Robotics (35/34), Cryogenesis (15/17) and Gravity Drive (5/8); G2, kept up longer, is used |\n| The villain\'s cat | Mr. Hugglesworth (TV Tropes), Mr. Cuddlesworth (G1) |\n| Lit dynamite out of the bucket machine | in the Santa level (Japanese wiki), no level named (P467) |')
r('the vending machine, the report form and the pocket computer; exact counts of dirt per level;','the vending machine, the report form and the pocket computer; the number of blood spots per level;')
open(p,'w',encoding='utf-8',newline='\n').write(s)
