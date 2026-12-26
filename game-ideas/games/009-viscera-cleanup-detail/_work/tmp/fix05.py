p='../05-story-and-characters.md'
s=open(p,encoding='utf-8').read()
def r(a,b,c=1):
    global s
    n=s.count(a); assert n==c,(a,n); s=s.replace(a,b)
r('The Japanese wiki answers "Is there an ending?" with yes: finish','Asked whether there is an ending, the Japanese wiki answers yes: finish')
r('A door near the incinerator then opens to Bob\'s hiding place with some things to collect (P269). Whether one meets him there is unclear: "you\'re one step behind him" (P116), another says he dies far away (P936, retold)',
  'Two gates past the incinerator and the clocking machine open, and behind them a door leads to a room that "contains Bob along with two collectibles" (Steam guide 332986059; it does not say whether he lives). A player writes "you\'re one step behind him" (P116), another that he dies far away (P936, retold)')
r('The altar and the cursed artifact behind it are **not for ours**',
  '**Where the nine notes lie** (same guide): (1) office, a small room behind two locked doors; (2) office, the room under ground behind the shelves; (3) Evil Science, locked room upstairs, code 2199; (4) Cryogenesis, far corner of the main room, behind barrels; (5) Caduceus, first room left of the start corridor, on a barrel; (6) Waste Disposal, among barrels where the first tunnel comes out; (7) Hydroponic Hell, corner behind a pillar at the end of the big hall; (8) Revolutionary Robotics, a corner of the incinerator room; (9) Unearthly Excavation, against a wall in the altar room, behind two locked gates (codes 1795 and 1104214539). Whoever threw away the two office notes gets them back by resetting the office from the main menu.\n\nThe altar and the cursed artifact behind it are **not for ours**')
r('spends millions on his cat Mr. Hugglesworth |','spends millions on his cat Mr. Hugglesworth (Cuddlesworth in a Steam guide) |')
r('"used as a doorstop" would do.','a box saying it was used as a doorstop would do.')
open(p,'w',encoding='utf-8',newline='\n').write(s)
