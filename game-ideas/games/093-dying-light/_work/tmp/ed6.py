import os
B='/home/claude/gmwork/games/093-dying-light/'
E=[
('07-controls-and-interface.md',[
("| Weapon wheel / switch |","| Shoot the grappling hook | middle mouse button | N461 |\n| Use a medkit | H | P466 |\n| Aim the bow | right mouse button | P274 |\n| Weapon wheel / switch |"),
("| Key scenes in the last fight | W A S D, then F: many times (N436) or held twice (N139) | N436, N139 |","| Key signs in the last fight | A, S, D, W, A, A, F, F (P694); N139 also counts six direction keys and then F, held twice; N436 speaks of pressing F many times | P694, N139, N436 |"),
]),
('01-gameplay.md',[
("about seven key presses shown on the screen; one wrong puts the player back to the first (N999); the keys are W A S D, then F many times (N436) or held twice (N139).","about seven (N999) or eight (P694) keys shown on the screen: A, S, D, W, A, A, F, F (P694), with F held (N139) or pressed many times (N436)."),
("| a miss kills at once (N960); the last sign","| a miss kills at once (N960). How far it throws one back is told differently: the whole scene again (N436), back to the first key only at one of them (N999), a save after nearly every key (P1042). The last sign"),
("The mine fell from the best tool against a nest to the worst because it made the rest useless (the reason is a guess).","The mine fell from one of the quickest tools against a nest (5.5 hits; only the buggy with 2 and a charged heavy blow with 5 were quicker) to by far the slowest, perhaps because it was too easy (guess)."),
("Every booster now works as a Night Hunter booster there: 105 seconds, 10 % faster, 10 % more damage, 35 % less damage taken.","Every booster except those with a single effect now works as a Night Hunter booster there: 105 seconds, 10 % faster, 10 % more damage, 35 % less damage taken. The speed booster keeps its own effect (15 % faster for 120 seconds), and so does the one for resistance (50 %)."),
("Some things were taken out of the mode; players name the shield and the revolver Last Wish and miss them (N527, N612, N639).","Some items were taken out of the mode; the post doesn't name them. Players miss the shield (N527, already in June 2021, and N612, May 2022) and Last Wish (N527, N639)."),
("Radio tower of the Old Town","Radio tower of the Antenna district"),
("| Night Hunter | the player-steered zombie | see section 10 | P142 |","| Night Hunter | the player-steered zombie of versus play; not the same as the Volatile. In one ending of The Following Crane becomes one (05, item 19) | see section 10 | P142, P245, P545 |"),
("which good players use to train (P418).","which good players use to train (P418). Real night doesn't come before the story's air drop mission is done (P206)."),
]),
('02-content.md',[
("Radio tower of the Old Town","Radio tower of the Antenna district"),
("| N64, P900 |\n| Unf","| N64, P900, P284, P660, N960 |\n| Unf"),
("taken out of versus play (Steam, 2022-05-03; N527, N612)","taken out of versus play (N527 in June 2021, N612 in May 2022; the post of 2022-05-03 says only that some items were removed)"),
("finish within 30 minutes (N62 says 31) | explosive arrows | P156, N62 |","finish within 30 minutes (N62 says 31; the time depends on the number of players, P75) | explosive arrows | P156, N62, P75 |"),
("| Dam | end of The Following | N341, P900 |","| Dam | end of The Following; in its power quest the small map shows nothing below ground | N341, P900, N960 |"),
("| Dam | inside, the small map shows nothing below ground | N960 |\n",""),
("repair two masts, collect protection money | climbs, people as enemies |","repair two masts, collect protection money; one who pays is Jafar, \"our friend\", whose legs they threaten to break (P640) | climbs, people as enemies |"),
("playing a wizard and waits for his wife |","playing a wizard and waits for his wife Jasmine |"),
]),
('05-story-and-characters.md',[
("(Steam, 2021) |","(Steam, 2022-01-24, 2022-01-28) |"),
("Both are infected and there is one dose.","Both are infected. Rais throws them his only dose and leaves, so that Crane must choose (P900)."),
("He keeps the file from the GRE, waves its helicopter away (P363) and stays in the city.","He keeps the file from the GRE, because it has guilt of its own (N937) and so that the city isn't bombed (P1011), waves its helicopter away (P363) and stays in the city."),
("The sun goes down and he turns (P900, P734, P417, P670).","The sun goes down and he turns (P900, P734, P417, P670). What he becomes is the Night Hunter, the figure one plays in Be the Zombie: P545 says so outright, P245 judges so by the howl and adds that the ending thus joins the story of that mode, P734 calls him the last hunter. P900, P670 and P1011 speak only of a Volatile."),
("Some players count three endings (N143, P226),","Some players count three endings (N143, P226; P382 heard of three and saw two),"),
("arms dealer, wizard for the orphans.","arms dealer, wizard for the orphans; waits for his wife Jasmine (subtitle)."),
]),
('04-art-and-look.md',[("spikes for the night hunter (","spikes for the Volatile (")]),
('images/index.md',[
("A Volatile, the night hunter: open jaw","A Volatile, the common hunter of the night (not the Night Hunter of versus play): open jaw"),
("speaks about waiting for his wife (subtitle Russian)","speaks about waiting for his wife Jasmine (subtitle Russian)")]),
('_work/keep.txt',[
("A Volatile, the night hunter: open jaw","A Volatile, the common hunter of the night (not the Night Hunter of versus play): open jaw"),
("speaks about waiting for his wife (subtitle Russian)","speaks about waiting for his wife Jasmine (subtitle Russian)")]),
('09-what-players-disliked.md',[
("Hellraid 10 hits and Bozak 12 hits among 1,000, all spellings counted (the pattern in 12 alone finds 9)","Hellraid 11 hits and Bozak 12 hits among 1,000, all spellings counted (the patterns in 12 alone find 10 and 9)"),
("One slip and it starts anew.","One slip is death (N960); how far back it throws one is told differently (01, section 14)."),
]),
('12-sources.md',[("| `hellraid\\|地狱突袭\\|хеллрейд` | 10 |","| `hellraid\\|地狱突袭\\|хеллрейд` | 10 (11 with хелрейд) |")]),
]
for f,rows in E:
    s=open(B+f,encoding='utf-8').read()
    for o,n in rows:
        if s.count(o)!=1: print('LEFT',s.count(o),f,o[:90]); continue
        s=s.replace(o,n)
    open(B+f,'w',encoding='utf-8',newline='\n').write(s)
