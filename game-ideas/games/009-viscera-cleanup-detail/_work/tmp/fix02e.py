p='../02-content.md'
s=open(p,encoding='utf-8').read()
def r(a,b,c=1):
    global s
    n=s.count(a); assert n==c,(a,n); s=s.replace(a,b)
r('Main sources: the makers\' patch notes (Steam news), the Japanese player wiki, TV Tropes, my own look at 99 pictures, reviews.','Main sources: the makers\' patch notes (Steam news), the Japanese player wiki, TV Tropes, two Steam guides (G1 = the guide to all achievements, 332986059; G2 = the "Punchomatic Cheat Sheet" for the report forms, 670115376; addresses in 12), my own look at 99 pictures, reviews.')
r('incinerator room with cells below; bathroom and locked room upstairs (G2)','an incinerator room with cells in it, all downstairs; bathroom and locked room upstairs (G2)')
r('one long copper-floored corridor, side branches round the incinerator (G2)','a single copper-floored corridor, side branches round the incinerator (G2)')
def cell(level,old,new):
    global s
    a=s.index('## The 22 main levels'); b=s.index('### Which levels'); lines=s[a:b].split('\n'); hit=0
    for i,l in enumerate(lines):
        c=l.split('|')
        if len(c)==8 and c[1].strip()==level:
            assert c[5].strip()==old,(level,c[5]); c[5]=' '+new+' '; lines[i]='|'.join(c); hit+=1
    assert hit==1,level; s=s[:a]+'\n'.join(lines)+s[b:]
cell('Paintenance Tunnels','many crates in a narrow zone','barrels (G2); many crates in a narrow zone')
cell('Unrefinery','barrels; zones four to five layers high','barrels, crates (G2); zones four to five layers high')
cell('Overgrowth','first aid','barrels (G2), first aid')
cell('Frostbite','not found','crates (G2)')
cell('Incubation Emergency','many crates, first aid; burn all growth and nests; fill the incubators with lamp and egg, shut their window','barrels (G2), many crates, first aid; burn all growth and nests; fill the incubators with lamp and egg, shut their window')
cell('Penumbra','light first','light first; barrels (G2)')
r('The goals are the ones named in patch notes and on the Japanese wiki, there may be more.','The goals are the ones named in patch notes, on the Japanese wiki and, for some stacking zones, in G2; there may be more.')
r('golden key (kitchen shelf) opens the cabin','golden key (in the kitchen) opens the cabin')
r('These are the true numbers the game checks a report against.','These are the numbers the game checks a report against, as the guide gives them for v1.14 (the last version is 1.145).')
open(p,'w',encoding='utf-8',newline='\n').write(s)
