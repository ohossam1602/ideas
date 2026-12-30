b='/home/user/gmwork/games/081-it-takes-two/'
def ed(f,pairs):
    s=open(b+f,encoding='utf-8').read()
    for a,c in pairs:
        assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,c)
    open(b+f,'w',encoding='utf-8').write(s)
ed('02-content.md',[
('| **Boss: vacuum tower** | round arena |','| **Boss: vacuum tower** | not described |'),
('| workbench, planks with yellow paint, glass bottles |','| planks with yellow paint, glass bottles, wide gaps |'),
('| fly through the swarm | race on an animal; the beetle hits the nest and dies |','| fly through the swarm | ride on an animal; the beetle hits the nest and dies |'),
('| sums on numbered sheets, steps in the right order |','| do sums by standing on numbered sheets while a kitchen timer stands beside |'),
('| walk through | only a look; can\'t be skipped, harms sensitive players |','| get through | nothing new to do, but everything flashes and shifts; can\'t be skipped, harms sensitive players |'),
('| gears, chains, falling floors | break a dome (title only) | exact timing of both |','| gears, chains | break a dome (title only) | – |'),
('| swimming, diving, moving water |','| swimming and diving with rules of their own |'),
('quiet talk after the storm; many call it the first tender moment | P68 |','quiet talk after the storm, in which the mood between the two changes | P68 |'),
('- Players call this the prettiest chapter (P542, N675).','- Favourite place of several players (P542, P755, N675).'),
('| – | – | boss fight in the ground | not described by players |','| – | – | a boss | not described by players |'),
('| cure Joy | both ride spiders and climb walls |','| free Joy from her sickness (guess from the guide titles) | both ride spiders and climb walls |'),
('ball pit (P87), plush pink cat with wings that shows its belly to be stroked (P137) and the little angel\'s tent (P662), sewn rabbit (036)','sewn rabbit (036)'),
('(049; P522, P306).\n\n### Chapter 4','(049; P522, P306).\n- Named by players without a place, perhaps here: ball pit (P87), pink flying cats with wings that offer their bellies to be stroked (P137), the little angel\'s tent with a fluffy being to pet (P662).\n\n### Chapter 4'),
])
ed('05-story-and-characters.md',[
('She sings. | P280, P67, P755 |','She sings. | P67, P755, P280 |'),
])
