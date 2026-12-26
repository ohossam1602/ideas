p='../10-similar-games.md'
s=open(p,encoding='utf-8').read()
a=s.index('### 2. PowerWash'); b=s.index('### 3.')
seg=s[a:b]
lines=seg.split('\n')
for i,l in enumerate(lines):
    if l.startswith('- **Better:**'):
        lines[i]='- **Better:** calm by design: a water jet with a range of washers, nozzles and extensions takes the dirt off where you point, the store page promises a "stress-free pace", and pressure is left to a separate Challenge Mode. Part 2 shares the campaign online, adds split screen, jobs in stages that open new areas, a home base to furnish, and new gear such as an abseiling rig and a cherry picker (store pages).'
    elif l.startswith('- **Worth learning:**'):
        lines[i]='- **Worth learning:** jobs built in stages that open one after another, a home that fills with what you collect, and, from the newer cleaners, letting the last few per cent finish by themselves (P951 describes such a "snap" at 90% for Crime Scene Cleaner). One former fan of VCD calls VCD "extremely tedious in comparison" (N603).'
s=s[:a]+'\n'.join(lines)+s[b:]
open(p,'w',encoding='utf-8',newline='\n').write(s)
