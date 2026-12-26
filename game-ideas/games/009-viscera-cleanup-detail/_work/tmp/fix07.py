p='../07-controls-and-interface.md'
s=open(p,encoding='utf-8').read()
def r(a,b,c=1):
    global s
    n=s.count(a); assert n==c,(a,n); s=s.replace(a,b)
r('- Trophies have a file of their own, and since 2016 a dated copy is kept each time you clock off.',
  '- Trophies have a file of their own, and since 2016 a dated copy is kept each time you clock off.\n- The files lie open in the folder Saves (AutoSave, Save0 and up, OfficeData with door codes, TrophyData, TrunkData, IncidentReportsData); careful players copy them before clocking off, so that being fired can be undone (Steam guide 332986059).')
r('5. No list of open duties, no progress, no word on what the painted squares mean.',
  '5. No list of open duties and no progress; a painted square has one word in it, such as Crates or Barrel, and nothing says how a thing must stand in it.')
r('**Machines:** arrow button or lever, state light, short joke text.','**Speed mode:** the time allowed stands in the top right corner (Steam guide 332986059).\n\n**Machines:** arrow button or lever, state light, short joke text.')
open(p,'w',encoding='utf-8',newline='\n').write(s)
