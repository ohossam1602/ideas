import sys
sys.path.insert(0,'/home/user/gmwork/games/091-grounded/_work/tmp')
from fixlib import apply
O='00-overview.md';G='01-gameplay.md';C='02-content.md';P='03-progression-and-economy.md';S='06-sound-and-music.md';I='07-controls-and-interface.md';L='08-what-players-liked.md';D='09-what-players-disliked.md';Q='12-sources.md'
rows=[
(O,"August and September 2021, April and October 2022 and December 2026","August and September 2021, April, May and October 2022 and December 2026"),
(O,"One player tells how a save can be carried from Game Pass to Steam (P775).","One player tells that progress and achievements came along from Game Pass to Steam (P775)."),
(O,"better Core i7-7700K or Ryzen 5 1600, 8 GB,","better Windows 11, Core i7-7700K or Ryzen 5 1600, 8 GB,"),
# 01
(G,"| Shield in hand | own damage 20 % lower | P735 |","| Shield in hand | own damage 20 % lower | P735 |\n| Second hand | holds a shield or a torch. A weapon for two hands needs both, so with it one has neither; since 0.6 the thing it pushed out comes back with the next one-handed weapon. Light beside a two-handed weapon comes only from a head lamp, and that costs the suit's bonus for three pieces (N828). In February 2026 one still complains that shield and torch keep falling out of the hand (N864) | N828, N864, P10; news, 2021-01-28, 2022-12-13 |"),
(G,"- They get stuck in or strike through rocks and walls (N115, P573).","- They get stuck in or strike through rocks and walls (N115, P573).\n- Land animals drown: a ladybug that ran off a stone into the pond (P306), and wolf spiders, which one player lures into a small puddle as a trap (P302; both July 2022). In early access one wrote the reverse, that spiders dive after the swimmer (P95, February 2021)."),
(G,"- **Detectors** for Raw Science and molars beep and point; they don't react","- **Detectors** for Raw Science and molars: a flash and a beep that did not show the direction in January 2021 (P87; later not said); they don't react"),
(G,"(at the latest since December 2022; P474, P579)","(moving: at the latest since December 2022, P375; with its load: P579, P654, P703)"),
(G,"loop 4 agrees with P600, P735, P781 and N684.","loop 4 agrees with P600, P735, P781 and N684. N629 (July 2024) speaks of weapons and also armour of tier 4 after the second run of New Game+; a word search through all reviews and posts found nobody else who names such armour."),
# 02
(C,"an upper yard behind the hill and the shed (added in 2022)","an upper yard, where the shed stands (its first part added in February 2022)"),
(C,"### Upper yard\n\n","### Upper yard\n\nP625 could get in only with clothes against heat, and nothing in the game said so beforehand; by P498 one can build stairs to nearly every place (03, section 3).\n\n"),
(C,"| fire ants with acid | 1.0 | news 2022-10-05; 033 |","| fire ants (acid: guess, section 2) | 1.0 | news 2022-10-05; 033, 034 (guess) |"),
(C,"in the Pond Lab without any hint (N750)","in the Pond Lab, behind a door that needs the manager's keycard, without any hint (N750)"),
(C,"P42, P607; 034","P42, P607; 038"),
(C,"| acid eats armour |","| acid (guess from the baby fire ant's acid damage); that it eats armour is a guess from their shield |"),
(C,"news 2023-05-10; P615; 033","news 2023-05-10, 2024-10-28; P615; 033, 034 (guess: red with a black abdomen)"),
(C,"killing many makes immune to its poison (P654)","killing many makes immune to its poison (P654); dies in a puddle (P302; other side in 01, section 8)"),
(C,"| swims after divers | ? | news 2024-06-18; 057 |","| swims after divers | P649 hints in irony at three hundred killed for one golden card (\"water spiders\", translated; that this one is meant is our reading) | news 2024-06-18; 057 |"),
(C,"long wind-up, chain of four, strong poison; calls young","long wind-up, chain of four, strong poison; shoots web, throws out spiderlings without end and eats them, which heals her and makes her faster (N814, N828); N622 also speaks of blows that can't be blocked"),
(C,"| easy: 1 of 10 (P498) |","| easy, 1 of 10, the lasers are the danger (P498). Other side: P938's group died again and again at a robot in the middle of the game, most likely this one (guess) |"),
(C,"| like the Assistant Manager, lasers go up and down | 0 of 10 (P498) |","| like the Assistant Manager, lasers go up and down (P498); nothing but those to dodge (P940). Most likely he is also the \"final boss\" of N836 (guess; December 2025): ten bouncing balls of lightning at once, a blow all round, and two spiders that come again when killed | 0 of 10 (P498), a stronger Assistant Manager (P940); \"absolutely ludicrous\" for one alone (N836, if he is meant) |"),
(C,"| easy to read (P427) |","| easy to read (P427). Other side: N557, N622, N814, N828 and N897 complain of her; on the hardest step she is worse than Hedge Broodmother and Mantis, and three hits kill in a fully raised heavy suit of tier 3 (N814) |"),
(C,"Insect Axe, Insect Hammer, bee and spider gear, Insect Bow","Insect Axe, Insect Hammer (needs a spider's fang: P302, July 2022), bee and spider gear, Insect Bow"),
(C,"| New Game+, from loop 4 | boss weapons |","| New Game+, from loop 4 | boss weapons (N629 names armour too, alone with that) |"),
(C,"Fire Ant Shield (blocking eats the attacker's armour)","Fire Ant Shield (\"Block Corrosion\": probably eats the attacker's armour, guess; news, 2023-05-10)"),
(C,"Bratburst and Splatburst bombs from fungus","Bratburst bomb from fungus (P427), Splatburst bomb, a bomb from stolen ant brood (P290, June 2022)"),
(C,"| no heat; faster reloading of bow and crossbow in a fight | ? |","| no heat; faster reloading of bow and crossbow in a fight | heavy (guess from N684) |"),
(C,"| strong poison; one of four suits that still serve in New Game+ | heavy | N684 |","| strong poison; one of the four suits that N684 still used in New Game+ (list below) | heavy (guess from N684) | N684 |"),
(C,"Broodmother Helm (poison).","""Broodmother Helm (poison).

**What still served in New Game+:** the list of one player after 338 hours (N684, December 2024, so before 1.4.7 let every armour rise to level 15):

| Kind | Names |
|---|---|
| Suits | Antlion and Black Widow with the Bulky upgrade, Ladybug and Roly Poly with the Sleek one. That all four are heavy is our conclusion: N684 says that only heavy suits of tier 3 hold out, and then names these |
| Hats | pupa, crow, bard |
| Close fight | Salt Morning Star and Sour Battle Axe up to loop 4, then infused weapons |
| From afar | Fire Ant Staff, Bard's Bow, spicy staff, crossbow |

Another view, from the time before New Game+ (January 2024): P560 calls the Broodmother suit, not the infected one, the best and a blessing for beginners."""),
(C,"with gum (lasts longer: P611); each also as \"+\" (0.5)","with gum (lasts longer: P611); \"Worker's Comp\" (carry two planks more, works once) and \"Hedge Lord\" (\"useless\", translated), both P55, September 2020; each also as \"+\" (0.5)"),
(C,"| Healbasa (0.6), bandage | quick healing | not said |","| Healbasa (0.6), bandage | Healbasa: healing (guess from the name; news, 2021-01-28). The bandage gives little: about 5 % of the health, so eight are needed (N144, July 2021); \"barely heal\" (N445, June 2023); a joke for N225, useless for N499 | not said |"),
(C,"found in the pond, can be planted at home |","found in the pond, can be planted at home; a plant for healing drinks takes an hour to grow (N880, who calls it cabbage; probably this one) |"),
(C,"pebble foundation, scaffold, blocks of ash° (P611), \"cement\" steps (P415)","pebble and clay foundation (P26), clay ramps (P930), scaffold, blocks of ash° (P611), cement (P415, P490)"),
(C,"They are lost in a custom game.","They are lost in a custom game. The one for all creature cards asks for the new cards of each loop as well (N814, N750)."),
# 03
(P,"Several players name that as the best part of the growth (P654, P433).","Two players like that part of the growth (P654, P703), though P703 finds their balance not ideal."),
(P,"| ZIP.R | keycard of the Assistant Manager opens its room in the Oak Lab | news, 2022-12-08 |","| ZIP.R | keycard of the Assistant Manager opens its room in the Oak Lab | news, 2022-12-08 |\n| Door of the stump lab | a switch in the Pond Lab, behind a door for the manager's keycard; nothing says which door it has opened | N750 |"),
(P,"- The game does not say where the missing part grows.","- The game does not say beforehand what bars a way (P625). What players name: diving gear for the Pond Lab and a gas mask for the haze (P625 finds these two easy to guess), a bomb for the stone before the Black Ant Lab, clothes against heat for the upper yard, an axe of tier 3 for the chip of the termites (all P625), the manager's keycard for the switch of the stump lab (N750), a tier 2 hammer for many molars (N554), a lure for three of the seven bosses (02, section 3). Other side: P498 finds such bars very few; who has enough material builds stairs to nearly every place.\n- The game does not say where the missing part grows."),
(P,"| Upper yard | jump up again: groups of large animals (N858, N629) |","| Upper yard | P625 could get in only with clothes against heat (section 3); then a jump up again: groups of large animals (N858, N629) |"),
(P,"few armours still counted before 1.4.7 (N684)","only four suits and a few single pieces still counted before 1.4.7 (N684, December 2024; list in 02, section 4)"),
(P,"| Stinger from a bee | about one in five | N541 |","| Stinger from a bee | about one in five | N541 |\n| A plant for healing drinks in the garden | an hour; N880 calls it cabbage, probably Muscle Sprouts | N880 |"),
(P,"the \"4\" of N628 can mean either count) |","the \"4\" of N628 can mean either count). N629 names armour of tier 4 too, after the second run of New Game+, alone with that |"),
(P,"(83 %, long waits between updates), October 2022","(83 %, long waits between updates), May 2022 (84 %, the month of the raids and of weaker weapons: 09), October 2022"),
(P,"| Antbassador | ants stay calm |","| Antbassador | ants leave one alone (guess: the post only mends that water fleas and diving bell spiders did so too) |"),
# 06
(S,"soft and dreamy by day, uneasy in caves, hard in fights.","soft and nostalgic (P951), calm at the base, tense in the fight with a spider (P703)."),
(S,"| By day in the yard |","| In the yard as a whole |"),
(S,"| P951, P830 |","| P951 |"),
(S,"| At the base by night | an own calm \"night base music\", plays from a certain size of base on | news 2022-10-17 |","| At the base | calm and relaxing (P703); by night an own calm \"night base music\", plays from a certain size of base on | P703; news 2022-10-17 |"),
(S,"the ear knows before the eye | P260, P611 |","the ear knows before the eye | P260, P611, P703 |"),
(S,"hisses before it bursts (since 1.0.1)","gives a warning sound before it bursts (since 1.0.1)"),
(S,"| Raw Science or a molar is near | P87, P95 |","| Raw Science (P87) or a molar (N572) is near; in early access also that a danger was found (P95) | P87, N572, P95 |"),
# 07
(I,"| One hand or two hands: not said in the list of weapons | P944 |","| One hand or two hands: not said in the list of weapons | P944 |\n| Second hand: taking another weapon keeps throwing shield or torch out of it (rule in 01, section 8) | N864 |"),
(I,"- What is not explained: anger of insects and raids (P288),","- What is not explained: anger of insects and raids (P288), what gear a place asks for (P625),"),
# 08
(L,"P636, P742: the last one is a bad review that says others should steal it)","P636, N742: the last one is a bad review that says every game of the kind should learn from it)"),
# 09
(D,"Which animal gives which part, which wall needs which axe,","Which gear a place asks for (P625), which animal gives which part, which wall needs which axe,"),
(D,"| N557, N776, N831 |","| N557, N776, N831, P762, P782 |\n| Black Widow | throws out spiderlings without end and eats them, which heals her and makes her faster; web; blows in quick chains (some of which can't be blocked, writes N622). P427 finds her easy to read | N557, N622, N814, N828, N897 |"),
(D,"| P270, P762, P782, P858 |","| P95, P270, P306, P858, N541, N642 |"),
# 12
(Q,"\"4\", either count: N628 |","\"4\", either count: N628; weapons and armour of tier 4 after the second run of New Game+: N629 |"),
(Q,"| Repainted foes |","| Black Widow | easy to read: P427 | among the worst: N557, N622, N814, N828, N897 | both, 02 and 09 |\n| Robots as bosses | easy: P498, P940 | hard: P938, N836 (which robot is our guess) | both, 02 |\n| Do spiders drown? | yes: P302 (July 2022), a ladybug too: P306 | they dive after the swimmer: P95 (February 2021) | both, 01 |\n| Is one barred without the right gear? | yes, and the game doesn't say so: P625, N750, N554 | seldom, stairs lead nearly everywhere: P498 | both, 03 |\n| Repainted foes |"),
# pictures
('images/index.md',"The yard from a rock at low sun: grass like a forest,","The yard from a rock at low sun, a player in a hood of leaves at the left with the thumb up: grass like a forest,"),
('images/index.md',"Two red ants with raised black abdomens on lamp-lit earth, a player behind.","Two red ants with raised black abdomens (fire ants, by our guess) on lamp-lit earth, a player behind."),
('_work/keep.txt',"The yard from a rock at low sun: grass like a forest,","The yard from a rock at low sun, a player in a hood of leaves at the left with the thumb up: grass like a forest,"),
('_work/keep.txt',"Two red ants with raised black abdomens on lamp-lit earth, a player behind.","Two red ants with raised black abdomens (fire ants, by our guess) on lamp-lit earth, a player behind."),
]
import re
base='/home/user/gmwork/games/091-grounded/'
# dry run first
bad=0; cache={}
for f,o,w in rows:
    t=cache.setdefault(f,open(base+f,encoding='utf8').read())
    if t.count(o)!=1: print('!!',t.count(o),f,'|',o[:100]); bad+=1
    else: cache[f]=t.replace(o,w)
print(len(rows),'rows, bad',bad)
if not bad and len(sys.argv)>1: apply(rows)
