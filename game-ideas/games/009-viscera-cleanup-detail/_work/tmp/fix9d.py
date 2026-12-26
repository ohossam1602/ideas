p='../02-content.md'
s=open(p,encoding='utf-8').read()
def r(a,b,c=1):
    global s
    n=s.count(a); assert n==c,(a,n); s=s.replace(a,b)
r('All levels are open from the start. The list runs from the smallest to the largest and shows the makers\' estimate of the time.',
  'All levels are open from the start. The game\'s own level list is sorted from the smallest to the largest (patch v0.37) and shows the makers\' estimate of the time; the table below goes by date added.')
r('A careful cleaner alone needs two to five times as long.','A thorough cleaner alone needs far longer: "Most levels solo will take somewhere between 2 and 5 hours to complete fully" (P423).')
r('are my guess from pictures and par times; the other sizes come from the makers.','are my own guess (from pictures, par times and the rooms the report guide names); the other sizes come from the makers.')
open(p,'w',encoding='utf-8',newline='\n').write(s)
