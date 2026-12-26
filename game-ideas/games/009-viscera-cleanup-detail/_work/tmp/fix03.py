p='../03-progression-and-economy.md'
s=open(p,encoding='utf-8').read()
def r(a,b,c=1):
    global s
    n=s.count(a); assert n==c,(a,n); s=s.replace(a,b)
r('| Trophies | any time | put a thing into the blue trunk before clocking off, find it in the office |',
  '| Trophies | any time | put a thing into the blue trunk before clocking off, find it in the office |\n| Collections | any time | 13 hidden collectibles, 3 painted eggs, 5 kinds of heads, name chips and the add-on sets (02); they stay only if that job ends at 80% or more |')
r('| "Employee of the Year" | 12 such photos | achievement; about 2% of owners have it |',
  '| "Employee of the Year" | 12 such photos | achievement; about 2% of owners have it. A save just before clocking off can be loaded again for the next photo (Steam guide 332986059) |')
r('| Below about 75 to 80% | fired: the office with all trophies is emptied | Wikipedia says 75%, P883 says 80% |',
  '| Below 80% | fired: the office with all trophies and things brought home is emptied | Steam guide 332986059, P883; Wikipedia says 75% |')
r('| Dirt to 95% | the shorter part | "95% in half an hour", then another hour for the last 4% (P266, retold) |',
  '| Dirt to 95% | the shorter part | "95% in half an hour", then another hour for the last 4% (P266, translated) |')
r('Par times range from about 0:39 (Athena\'s Wrath, Caduceus) to 2:39 (Revolutionary Robotics) (Japanese wiki, 2026-12-25). "the opposite of relaxing" (P636). Used by few.',
  'Listed par times run from 0:22 (Section 8) to 2:39 (Revolutionary Robotics) (Japanese wiki and Steam guide, partly old; see 02). The mode takes the dice out: no body parts from the machines, no adverts from the vending machine, and the lift never jams (patches v0.34, v0.36, v1.07). One player calls it "the opposite of relaxing" (P636). Used by few.')
open(p,'w',encoding='utf-8',newline='\n').write(s)
