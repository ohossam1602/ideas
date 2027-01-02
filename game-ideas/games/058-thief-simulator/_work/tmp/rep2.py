import sys,os
sys.stdout.reconfigure(encoding='utf-8')
E=[
# 01
("01-gameplay.md","send you to the last checkpoint. There is no prison and no fine.","send you to the last checkpoint (hitting somebody: reviews, Jun 2020, Oct 2021, Jan 2023 and Jul 2024; TV Tropes). One player saw it otherwise: whoever is hit with the crowbar lies on the floor for five seconds and the alarm goes off at once (review, May 2026). There is no prison and no fine."),
("01-gameplay.md","televisions, consoles and paintings do not (Guide 2018; review, Jun 2023).","televisions, consoles and paintings do not (Guide 2018; review, Jun 2023). Players saw small things return faster, see section 17."),
("01-gameplay.md","that works only from outside, not from inside (reviews, Nov 2020, Jan 2025, Apr 2025 and Feb 2026), which costs you this way out.","that works only from outside, not from inside (reviews, Nov 2020, Jan 2025, Apr 2025 and Feb 2026), and two players found no way at all (Jun 2021, May 2022). One had to go out, shut it and so block his only entrance (Nov 2020); another pulls it to from outside and slips in quickly (Jan 2025)."),
("01-gameplay.md","One player found the cameras on again after one hour (review, Jul 2026) |","One player found the cameras on again after one hour (review, Jul 2026), another says that devices are reset as soon as you go a little away from the building (Apr 2023). While the police are still around, a panel lets you play the puzzle to the end but unlocks nothing and does not say so (Dec 2026) |"),
("01-gameplay.md","and \"DETECTED\" on a red minimap (048, 101) or in the band itself (049).","and \"DETECTED\" on a red minimap (048, 101) or in the band itself (049). Players also name \"Blocking path\", \"Weird parking spot\", \"Doing something shady\", \"Trespassing\" and \"Seen by tenant\" (review, Nov 2019). So short words do give some reasons, but not which trace gave a break-in away."),
("01-gameplay.md","beginners sell there before they see the order list, and one needed story thing, the evidence box of the last chapter, could even be sold for ever, so that the story had to be begun again (review, Oct 2021).","beginners sell there before they see the order list (review, Oct 2021), and one needed story thing, the evidence box of the last chapter (02, section 10, task 26), could even be sold for ever, so that the story had to be begun again (another review, Oct 2021)."),
("01-gameplay.md","some say that it happened in a correct space too (reviews, May 2022 and Apr 2023).","some say that it happened in a correct space too (reviews, May 2022 and Apr 2023). Two players advise a spot by trees or grass, far from road and pavement (Nov 2019, Feb 2026); a third was reported even deep in the wood (Sep 2026)."),
("01-gameplay.md","and then near the car (review, Jun 2020).","and then near the car (review, Jun 2020). You leave in the stolen car, and your own comes home by itself with the loot in it (review, Feb 2026). Big things cannot be put into a stolen car (review, Mar 2022). Once sold, a stolen car stands in its garage again (patch 1.07; review, Nov 2019)."),
("01-gameplay.md","so finish them first (reviews, Jul 2024 and Jan 2025).","so finish them first (reviews, Jul 2024 and Jan 2025): some things can then no longer be stolen and some places no longer reached, and the day bars shown differ from what people really do (Jan 2025). Hard mode can be combined with it (review, Apr 2019)."),
("01-gameplay.md","- Cars push people into rows;","- Big flat things thrown the wrong way vanish until you leave the quarter and come back (review, Dec 2026).\n- Swimming pools are traps: whoever falls in does not get out again (reviews, Jun 2020, Sep 2026 and Nov 2026).\n- Cars push people into rows;"),
("01-gameplay.md","| Darkness hides you |","| Loot is back | After 24 game hours (Guide 2018) | The small things after less than an hour (Mar 2020); most valuables at each return to the quarter (May 2024) |\n| Darkness hides you |"),
# 02
("02-content.md","car lift. Destroyed at the end of the first story part |","car lift. Big things, also those of a BlackBay set, have to stand on the floor (Guide 2018; review, Dec 2026). Destroyed at the end of the first story part: what stood openly can be lost, so buy the new home and carry everything over before you take the parcel (review, Jun 2024, 104 votes) |"),
("02-content.md","job: destroy the motorcycle (4,500); two gates to hack |","job: destroy the motorcycle (4,500); two gates to hack. By one review (Jul 2024) the cameras cannot be switched off and the walls are too high and have no plant or pipe, so the hacked car gate is the only way; the loot on the right behind the second gate has no hiding place near it, and guards pass there almost all the time |"),
("02-content.md","then put the USB stick into the evidence box at home (reviews, Dec 2024 and Nov 2026)","then put the USB stick into the evidence box (reviews, Dec 2024 and Nov 2026; it probably stands at home, guess). Never sell this box: without it the story cannot go on (Oct 2021). If it does not react, the console word `solazy` pushes the story on (Dec 2024)"),
("02-content.md","but the spot is one floor up (review, May 2025, Japanese)","but the spot is one floor up (review, May 2025, Japanese). In Nov 2019 the spot in the garage did not react for one player, who could not finish the story"),
("02-content.md","press the detonator, credits (110, 111) |","press the detonator, credits (110, 111). A stolen car used for this drive is gone afterwards and has to be stolen again (reviews, Oct 2019 and Apr 2025) |"),
("02-content.md","| Forklift, skid loader | 305 |","| Vinny's car | 304 (two reviews call 304 Vinny's house) | Model and alarm not found (reviews, Oct 2019 and Aug 2026) |\n| Forklift, skid loader | 305 |"),
("02-content.md","One point per level","One point per level"),
("02-content.md","| Cloaking device | 150,000 (reviews, 2025) |","| \"Bumper\" | not found | not found | A faster but louder and less exact opener for the locks of the first two lockpicks (review, May 2025); perhaps the unnamed \"new tool\" of patch 1.8 (guess) |\n| Disguise (\"suit\") | 1,000 (review, Jul 2026) | not found | Works once, then you buy a new one (Jul 2026); a Russian player says it helps little (Dec 2025). Patch 1.9 speaks of residents \"spotting you in a disguise\" |\n| Cloaking device | 150,000 (reviews, 2025) |"),
("02-content.md","| Tools | 20 in the base game,","| Tools | 22 in the base game, two of them known only from players' words,"),
("02-content.md","and a buyer appears on BlackBay only for a complete collection.","and a buyer appears on BlackBay only for a complete collection. Safes here have several dials."),
# 03
("03-progression-and-economy.md","Players finish with 120,000","Stolen cars never run out either, because they stand in their garages again once they are sold (section 4, \"One car\"): \"you can repeatedly steal cars to make loads of money\" (review, Nov 2019). Players finish with 120,000"),
("03-progression-and-economy.md","before the sum is reached.","before the sum is reached. Count endless sources too, such as cars that come back."),
# 05
("05-story-and-characters.md","puts the stick into an evidence box at home, steals","puts the stick into an evidence box, steals"),
("05-story-and-characters.md","were missing afterwards (review, Jun 2024, 104 votes, Chinese).","were missing afterwards (review, Jun 2024, 104 votes, Chinese). Another got a black screen after the parcel and lost a day of saves (review, Dec 2024, Chinese)."),
("05-story-and-characters.md","is a good example of a planted hint.","is a good example of a planted hint, and useful too: whoever ignores it can lose things."),
("05-story-and-characters.md","at the end a figure in the mansion |","at the end a figure in the mansion, which after patch 1.9 one player saw twisted and broken (Dec 2026) |"),
# 00
("00-overview.md","start New Game+ with all skills and no tools.","start New Game+ with all skills and no tools (do contracts and add-ons before that: they no longer work properly there, 01, section 11)."),
# 08
("08-what-players-liked.md","the cloak as last prize.","the cloak as last prize. Contracts and add-ons suffer in New Game+ (01, section 11)."),
# 09
("09-what-players-disliked.md","About 13 of 997 say plainly that there is no manual save (word search in several languages, hits read).","At least 15 of 997 say plainly that there is no manual or free save (word search in ten languages, hits read; word list in 12)."),
("09-what-players-disliked.md","| about 13 |","| at least 15 |"),
("09-what-players-disliked.md","an unlocked door, an open window, a light. Nothing shows","an unlocked door, an open window, a light. A small replay shows the moment (review, Jun 2024), and one has to guess the rest. Nothing shows"),
("09-what-players-disliked.md","**Today.** A \"heard\" sign","**A trap inside it.** An open window is a trace, but it cannot be shut from inside, only from outside (five reviews, Nov 2020 to Feb 2026; two more found no way at all, Jun 2021 and May 2022). So the thief either leaves the trace or blocks his own way in.\n**Today.** A \"heard\" sign"),
("09-what-players-disliked.md","or lost by a bad save, nothing gives it back.","or lost by a bad save, nothing gives it back. One player sold the evidence box of the last chapter by mistake and had to begin again (Oct 2021)."),
]
bad=0
for f,o,n in E:
    if o==n: continue
    s=open(f,encoding='utf-8').read(); c=s.count(o)
    if c!=1: print('!!',c,f,o[:80]); bad+=1; continue
    open(f,'w',encoding='utf-8',newline='\n').write(s.replace(o,n))
print('bad',bad,'of',len(E))
