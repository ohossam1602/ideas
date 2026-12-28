exec(open('/home/user/gmwork/games/095-return-of-the-obra-dinn/_work/tmp/edit.py',encoding='utf-8').read())
edit('07-controls-and-interface.md',[("no sudden attack (P275, P583)","nothing attacks you (P583, P740)")])
edit('10-similar-games.md',[("P763 a spiritual pair.","P763 feels Obra Dinn as its successor in spirit.")])
p=B+'12-sources.md';t=open(p,encoding='utf-8').read()
a=t.index('Counted on 28 December 2026');b=t.index('"Estimate" in 08 and 09 means')
new='''Counted on 28 December 2026 in the 989 bad and 999 good reviews. One review counts once. The full lists with the words in all languages stand in `_work/notes.md`. A word hit is no opinion: so a sample of the hits of each list was read, picked by chance with a fixed start number, or all of them where there were few. The last column says how many of those read mean what is written there (first bad, then good reviews).

| Subject | Main English words (others: Chinese, Russian, French, German, Spanish, Portuguese, Korean, Japanese, Turkish, Polish, Italian) | Bad | Good | Hits read, and how many mean it |
|---|---|---|---|---|
| Music and sound | music, soundtrack, OST, sound design | 147 | 272 | praise: 10 of 14 bad; good not judged |
| Voices | voice act, voiced, voices, accent | 79 | 119 | praise: 6 of 14; 9 of 14 |
| Look | art, visual, graphic, aesthetic, 1-bit | 416 | 432 | a subject only, not judged |
| Wish to forget | forget, erase my memory, amnesia, wipe my memory | 24 | 105 | the wish: 0 of 24; 19 of 24, a first reading by the checker found 17 of 20 |
| Detective, clever | detective, sherlock, genius, clever, smart | 139 | 265 | praise: 6 of 14; 12 of 14 |
| Unique | unique, one of a kind, nothing like, original | 120 | 218 | praise: 7 of 14; 12 of 14 |
| Masterpiece, best | masterpiece, best detective/puzzle/mystery/game | 19 | 146 | not read, not used in 08 |
| Story | story, narrat, plot | 361 | 437 | a subject only, not judged |
| Told backwards | reverse order, backwards, non-linear, out of order | 17 | 35 | the way of telling: 16 of 17 (8 as a fault); 14 of 16 |
| Detail | detail | 142 | 203 | complaint: 8 of 14; praise: 9 of 12 |
| Book | book, journal, logbook | 146 | 90 | something is missing in it: 12 of 14; a judgement of the game's book: 5 of 14 |
| One maker (strict) | Lucas Pope, one-man, solo dev, made by one person | 34 | 173 | the maker: 15 of 20; 20 of 20 |
| No hand-holding | hand-hold, hold your hand, spoon-feed | 17 | 29 | 8 of 17; 14 of 16 |
| No way from the book, walking back | fast travel, teleport, from the book, walk back, backtrack | 114 | 54 | complaint: 16 of 16; 9 of 16 |
| Waiting | unskippable, skip, wait, timer, wisp, fog, cutscene | 167 | 83 | complaint: 13 of 16; 7 of 16 |
| Eyes, hard to see | eye strain, eyes, headache, hard to see/tell/read, blurry, pixel | 169 | 122 | sore eyes or can't see: 15 of 20; 6 of 20 |
| Sore eyes, headache (strict) | hurt, strain, tire near eyes; headache, migraine | 85 | 31 | 20 of 20; 19 of 20 |
| Sickness (strict) | motion sick, nauseous, dizzy, feel sick, 3D sickness | 83 | 49 | a trouble: 15 of 16; 23 of 30 |
| Guessing | guess, brute force, trial and error, cheese | 192 | 206 | a fault: 12 of 16; told of oneself: 8 of 16 |
| Causes unclear | two of the words spear, spike, stab, knife, claw, sword near each other; ambiguous | 57 | 105 | complaint: 9 of 16; 6 of 16 |
| Translation | translat, localiz | 15 | 59 | complaint: 14 of 15; 9 of 16 |
| Outside knowledge | accent, stereotype, profiling, racis, tattoo, native speaker | 75 | 98 | complaint: 12 of 16; 3 of 16 |
| Notes | note, notepad, pen and paper | 74 | 90 | misses them or dislikes taking them: 10 of 20; tells of own notes on paper: 13 of 20 |
| Last chapter disappoints | ending or last chapter near disappointing, flat, weak and so on | 16 | 7 | 14 of 16; 6 of 7 |
| Boring, repetitive | boring, tedious, repetitive, monotonous, chore, slog | 295 | 47 | complaint: 16 of 16; 6 of 16 |
| Price (strict) | price, expensive, dollars, on sale, discount | 73 | 54 | speaks of the price: 19 of 20 (14 find it too dear); 17 of 20 (12 find it worth it) |
| Second run for an achievement | captain did it; achievement near second, replay, save | 15 | 18 | 14 of 15; 14 of 18 |
| With others | with friends, with my wife and so on, together with | 1 | 16 | 1 of 1; 12 of 16 |
| Tutorial | tutorial | 25 | 20 | misses explanations: 16 of 25; 5 of 20 |
| Loud or repeated music | music or sound near loud, repetitive, annoying; volume slider | 34 | 5 | complaint: 26 of 34; 4 of 5 |
| Papers, Please | the title | 45 | 80 | the title leaves no doubt |

Six rows were counted again in the first repair, because the older numbers couldn't be repeated with the noted lists (told backwards, detail, book, tutorial) or because the list caught wrong words: "price" also found the Russian, Spanish and Polish words for "scene", "one maker" the Chinese for "first person", "sickness" the English "ad nauseam".

'''
t=t[:a]+new+t[b:]
open(p,'w',encoding='utf-8').write(t)
edit('12-sources.md',[
("Eleven searches were made.","Fourteen searches were made, eleven for the first version and three for the first repair."),
("| Gameranx, Common Sense Gamer, Ludo Guide, Gameplay Tips, Walkthrough King | their own sites | solutions and crew list |",
 "| Gameranx, Common Sense Gamer, Ludo Guide, Gameplay Tips, Walkthrough King | their own sites | solutions and crew list |\n| Return of the Obra Dinn Wiki | obradinn.fandom.com, among others the addresses /wiki/Murder,_part_2 and /wiki/Thomas_Sefton | the chapter \"Murder\" has a part 2; a person named Thomas Sefton has a page of his own (job and fate not in the title). The wiki is known to refuse programs |\n| Twinfinite | twinfinite.net/guides/return-of-the-obra-dinn-lazarette-get-to/ | how to get to the lazarette |\n| Game Informer, 18 October 2018 | gameinformer.com | 10 spoiler-free tips for solving puzzles |\n| Showgamer, Prodigy Gamers | showgamer.com; prodigygamers.com | names and fates of all crew members |\n| Gameplay Tips | gameplay.tips/guides/3292-return-of-the-obra-dinn.html | \"How You're Supposed to Identify People\" |\n| The Cutting Room Floor | tcrf.net | page exists: a site about things left unused in games |\n| Wikipedia; PC Gamer review | en.wikipedia.org; pcgamer.com | pages exist |"),
("| Number of scenes | 44 (N329), 45 (N890), 49 (P511), about 40 (P349) | \"44 to 49\" |",
 "| Number of scenes | 44 (N329), 45 (N890), 49 (P511), about 40 (P349), 61 (P31, who may count every death) | \"44 to 49\" |"),
("third mate opens the cage, others help at the hatch |",
 "third mate opens the cage, others put it into the sea |\n| What makes the kraken leave | the captain kills the captives (N672, N983, P100); the third mate has the shell given back to the sea creatures (P820, and P88 in a summary) | both named in 02 and 05 |\n| Right cause for the woman bleeding at the neck | strangled (N345, N769), clawed (P83, N769) | both named |\n| Whom the second mate stabs | an Italian (P429, P958); P485 has \"a mysterious passenger\" in the female form | the Italian |"),
("| Boat flung up by the kraken | three men, all drowned (P958); four people who live on in Africa (N878) | two different boats, P958 followed |",
 "| Boat flung up by the kraken | three men, all drowned (P958); four people who live on in Africa (N878). N87 sees four get in and one of them killed | two different boats, P958 followed |\n| Music with percussion | P88 calls percussion the leading part, P519 remembers drums; P60, P518 and P895 put the strings first | all named in 06 |"),
("names of first and fourth mate, gunner, cook, purser, stewards |",
 "names of first and fourth mate, gunner, helmsman, cook, purser, carpenter, butcher, stewards; the English spelling of Xie Yiming° and Liu Fusheng° |"),
("| Which chapter holds the slaughter of the cow and several smaller deaths | solutions |",
 "| Which chapter holds the slaughter of the cow, the clubbing of the Dane and several smaller deaths; who the ten or so vanished people are | solutions |"),
])
