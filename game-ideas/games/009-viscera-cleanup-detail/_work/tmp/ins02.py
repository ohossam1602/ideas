p='../02-content.md'
s=open(p,encoding='utf-8').read()
num=open('tmp/numbers.md',encoding='utf-8').read()
def r(a,b,c=1):
    global s
    n=s.count(a); assert n==c,(a,n); s=s.replace(a,b)
r('## The office\n',num+'\n## The office\n')
r('**Name chips (P.I.D.) per level,** which is also roughly the number of dead people: Revolutionary Robotics 35, Unearthly Excavation 30, Cryogenesis 15, Caduceus 12, Evil Science 11, Athena\'s Wrath 10, Hydroponic Hell 9, Gravity Drive 5 (other levels: not found). A body that is mostly whole has its chip beside it (G1).',
  '**Name chips (P.I.D.):** one for every dead person (428 in all, table "Dead, casings and holes per level"); a body that is mostly whole has its chip beside it (G1). Thirty carried home give an achievement.')
r('- Par times of Gravity Drive (lowered in v1.092), Overgrowth, Frostbite, Incubation Emergency, Uprinsing, Penumbra and Pestilent Penitentiary; floor plans of any level; exact numbers of blood spots, casings and holes per level.\n- Name chips of the other levels; collectibles inside the later free levels, if there are any.',
  '- Par times of Gravity Drive (lowered in v1.092), Overgrowth, Frostbite, Incubation Emergency, Uprinsing, Penumbra and Pestilent Penitentiary; floor plans of any level; the number of blood spots per level.\n- Collectibles inside the later free levels, if there are any.')
r('Japanese wiki, TV Tropes, PCGamingWiki, WeMod, Vandal, one Steam guide, 2,006 reviews.','Japanese wiki, TV Tropes, PCGamingWiki, WeMod, Vandal, two Steam guides, 2,006 reviews.')
r('| Achievements | 85 | Steam, 2026-12-25 |','| Achievements | 85 | Steam, 2026-12-25 |\n| Dead to identify, casings, bullet holes | 428, 1,745, 1,169 | sums over the 26 places (table below) |')
open(p,'w',encoding='utf-8',newline='\n').write(s)
