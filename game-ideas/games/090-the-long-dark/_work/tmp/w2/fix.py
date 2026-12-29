G='/home/claude/run/game-ideas/games/090-the-long-dark/'
def rep(f,prs):
    s=open(G+f).read()
    for a,b in prs:
        n=s.count(a)
        if n!=1: print('!!',f,n,a[:70]); continue
        s=s.replace(a,b)
    open(G+f,'w').write(s)
rep('_work/tmp/w2/12tail.md',[
("Known to refuse programs. Its robots.txt was opened once by mistake; it bars our reader, so no page of it was read","Known to refuse programs and on our list of sites not to open. Its robots.txt was opened once all the same; it bars our reader. No page of the wiki was read"),
("| A German technical test |","| Not known what it held |"),
])
rep('07-controls-and-interface.md',[
("| Lower left | four round icons: warmth, fatigue, thirst, hunger; arrows for speed up or down; under them the bar of Condition | always, or only when something changes (option \"Contextual\") |",
 "| Lower left | four rings that run empty: thermometer (warmth), eye (fatigue), drop (thirst), stomach (hunger); small arrows under a ring for how fast it falls, a plus when it rises; an empty need becomes a red smear; under them the bar of Condition with a heart (`037`, `038`, `039`) | always, or only when something changes (option \"Contextual\") |"),
("| Lower right | ammunition or light left | with the thing in hand |\n| Upper middle | shelter from wind | when sheltered |\n| Edge | lines of smell, slope sign, weak ice, risk of an illness with its percent | when true |",
 "| Lower right | cartridges in the gun as strokes with the number in the pack beside them (ten strokes and \"24\" in `038`), or the bar of the burning torch (`037`) | with the thing in hand |\n| Lower right, in the corner | a small weight: load; red when it is too much (`038`, `039`), white in `001` | when it matters |\n| Upper middle | a shield with a spiral: shelter from wind (`001`, `038`) | when sheltered |\n| Upper left | a small house with the key [Y] inside a house (`037`), presumably for moving furniture (guess) | indoors |\n| Over the thing | choices with a mouse sign each, for instance the two over a caught rabbit (`040`) | when one must choose |\n| Place not seen in a picture | lines of smell, slope sign, weak ice, risk of an illness with its percent | when true |"),
("(jp hints and beginner; news 17 September 2015, 22 October 2019. The places of the two \"edge\" and \"lower right\" signs are from descriptions, not from a picture: the picture writer should check them.)",
 "(jp hints and beginner; news 17 September 2015, 22 October 2019; places by the pictures in `images/` whose numbers stand in the table. Sprint bar and morale bar are in none of them.)"),
])
rep('01-gameplay.md',[
("An icon at the top shows when you stand sheltered (jp hints).","An icon at the top, a shield with a spiral, shows when you stand sheltered (jp hints; `images/038-aurora-night-with-rifle-and-signs.jpg`)."),
("So the most useful night is also the most dangerous one.","So the most useful night is also the most dangerous one. Pictures: `images/047-lamp-wakes-over-the-rails.jpg`, `048`, `009`, and `050` for the flashlight."),
("A ring over it shows the state.","A ring over it shows the state (six plates in use: `images/037-cooking-on-six-plates.jpg`)."),
("means sight of a few metres, strong wind chill and wear on clothes;","means sight of a few metres (`images/004-milton-tower-in-blizzard.jpg`), strong wind chill and wear on clothes;"),
("(blox wildlife, jp hunting, namu animals.) *Fire and wolves changed:*","(blox wildlife, jp hunting, namu animals. Pictures: rabbit in the hands `images/040`, bear `041` and `042`, wolf `043`, wolves driven off by a flare `044`.) *Fire and wolves changed:*"),
("Four round icons sit at the lower left: **warmth, fatigue, thirst, hunger**.","Four round icons sit at the lower left: **warmth, fatigue, thirst, hunger** (`images/039-tired-sign-turns-red.jpg`)."),
])
rep('02-content.md',[
("**Link zones:** the Ravine","**Pictures** (in `images/`; *guess* = recognised by a landmark, not proven): Mystery Lake `011`, `012`, `013` (guess), its dam `014` (guess); coast `026` (guess); Pleasant Valley `028`, `029` (guess); Desolation Point `025`, `033` (guess); Timberwolf Mountain `017` (guess); Forlorn Muskeg `022`, `023`, `024` (guess); Mountain Town `001` to `004`, `006`, `009`, `010`, and `005`, `007` (guess); Blackrock `030`; Perseverance Mills `032` and the radio telescope `031` (guess). None of the other regions. How each looks is told in 04, section 5.\n\n**Link zones:** the Ravine"),
])
rep('03-progression-and-economy.md',[("The full proposals for our game stand in 11 (written later).","The full proposals for our game stand in 11.")])
rep('08-what-players-liked.md',[
('"Tales from the Far Territory": three regions, three tales, recipes, sledge, trader, camera.','"Tales from the Far Territory": four regions (one of them a small junction), three tales, recipes, sledge, trader, camera.'),
("on OpenCritic 77 (54 reviews, 69 % of the critics recommend the game; the overview gives 78, read on another page or day)","on OpenCritic 77 (54 reviews, 69 % of the critics recommend the game; an earlier reading gave 78)")])
rep('00-overview.md',[
("OpenCritic 78 (read December 2026)","OpenCritic 77 or 78 (two readings, December 2026); single magazines in 08 and 09, \"The press\""),
("Pork tins, stimulant syringes and pills, the bar in Episode Five, the magic signs of the Darkwalker, the ghostly autumn event. Each is marked with a clean replacement in 02 (sections 2, 3, 6, 9, 11). The game has no gambling, no paid chance and no love scenes in the sources read; alcohol was not found among its things.",
 "Pork tins, stimulant syringes and pills, the bar in Episode Five, the magic signs of the Darkwalker, the ghostly autumn event: each is marked with a clean replacement in 02 (sections 2, 3, 6, 9, 11). Molly's cigar and the hero's past drinking: 04 (section 15) and 05 (section 12). The game has no gambling, no paid chance and no love scenes in the sources read; alcohol was not found among the things one can carry."),
])
# index
s=open(G+'images/index.md').read()
a="(torch orange, flare red, marine flare blue: the last by the picture)"
assert s.count(a)==1
s=s.replace(a,"(a torch burns orange, this flare blue)")
s=s.rstrip()+"""

## What the set holds and what is missing

- **72 pictures:** 21 from the Steam store and the rest from players' public screenshots on Steam, among them some film or painted pictures (`063`, `068` to `072`). Twelve candidates were left out: doubles, edited or cropped pictures, a joke, and northern lights that looked nearly like others.
- **Names of places.** Players' screenshots carry no place name. A name without "guess" is written in the picture or given by the player; "guess" means recognised by a landmark that 02 describes.
- **No picture was found of:** the menus, pack, clothes, map, radial menu, crafting and harvesting screens; living deer, moose, cougar, ptarmigan and timberwolves; Broken Railroad, Bleak Inlet, Ash Canyon and Hushed River Valley for certain; the four regions of *Tales*, the trader's radio and box; Iron Road and its train. The candidates that had been collected held none, and no new pictures could be fetched in this sitting. For these the words in 02, 04 and 07 must do.
- **Colours** measured in the pictures stand in 04, section 4.
"""
print(s.count('store.steampowered.com/app/305620'))
open(G+'images/index.md','w').write(s)
