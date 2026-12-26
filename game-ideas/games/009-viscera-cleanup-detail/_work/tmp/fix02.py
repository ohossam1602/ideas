p='../02-content.md'
s=open(p,encoding='utf-8').read()
def r(a,b,c=1):
    global s
    n=s.count(a); assert n==c,(a,n); s=s.replace(a,b)
r('"Par" is the time shown at the clocking machine and used for the speed mode (Japanese wiki, page of 2025-01-30; "?" = not found). A careful cleaner alone needs two to five times as long.',
  '"Par" is the time shown at the clocking machine and used for the speed mode (Japanese wiki, page of 2025-01-30; * = Steam guide G1, times of 2015; "?" = not found). The makers changed most of them in v1.092 (December 2017), so read all as rough. A careful cleaner alone needs two to five times as long.')
for lv,par in [('| Section 8 | July 2013 | small, ? |','| Section 8 | July 2013 | small, 0:22:04* |'),
 ('| Splatter Station | July 2013 | small, ? |','| Splatter Station | July 2013 | small, 0:31:24* |'),
 ('| Rust-Station East | July 2013 | small, ? |','| Rust-Station East | July 2013 | small, 0:31:13* |'),
 ('| Zero-G Therapy | July 2013 | small, ? |','| Zero-G Therapy | July 2013 | small, 0:30:55* |'),
 ('| Hydroponic Hell | Sept 2014 | large, ? |','| Hydroponic Hell | Sept 2014 | large, 1:46:32* |'),
 ('| Paintenance Tunnels | Oct 2014 | small to medium, ? |','| Paintenance Tunnels | Oct 2014 | small to medium, 1:04:01* |'),
 ('| Unrefinery | Dec 2014 | small, ? |','| Unrefinery | Dec 2014 | small, 0:53:00* |')]:
    r(lv,par)
r('| volcano lair 1975: beach, conference room, shark pool, rocket silo, control dome |','| volcano lair of 1975, about five floors: beach, start room, shark pool, holding cells, conference room with the villain\'s office, cold laboratory, rocket silo, a house guarded by lasers, death-ray room |')
r('| Welder | most levels | closes holes, shrinks and burns flesh |','| Welder | most levels | closes holes; paper, guts, plants and glass splinters vanish, limbs and heads shrink to a lump that stains nothing, tins, buckets and bins only bend (Japanese wiki) |')
r('| Janitor\'s Trunk | every level | takes things home and to other levels |','| Janitor\'s Trunk | every level | takes things home and to other levels; a thing too big may sit on top and still travel (G1) |')
r('| Big Banger radio | many levels | plays music, hops, breaks |','| Big Banger radio | every level (G1); the add-ons and small levels have their own | plays music, hops, breaks |')
open(p,'w',encoding='utf-8',newline='\n').write(s)
