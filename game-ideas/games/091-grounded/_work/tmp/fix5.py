import sys; sys.path.insert(0,'/home/user/gmwork/games/091-grounded/_work/tmp')
from fixlib import apply
O='00-overview.md'; G='01-gameplay.md'; C='02-content.md'; P='03-progression-and-economy.md'; A='04-art-and-look.md'; S='05-story-and-characters.md'; M='06-sound-and-music.md'; K='07-controls-and-interface.md'; L='08-what-players-liked.md'; D='09-what-players-disliked.md'; T='10-similar-games.md'; Q='12-sources.md'
apply([
# motion blur, sickness
(A,'One player had to dig out settings to switch off depth blur and motion blur, because the soft focus made him sick (P326; 07).',
   'The soft focus is too strong for some: one shows how to switch depth blur and motion blur off in a file (P326; 07), another got so sick from it in 2021 that 15 to 20 minutes were the limit, and asked for a switch (N156).'),
(K,'| Depth blur, motion blur off | only in a file:','| Depth blur, motion blur off | motion blur: a player names a switch in the options (P302, July 2022); depth blur only in a file:'),
(K,'Motion sickness is named by seven players (N115, N156, N306, N927, P326, P957, P985); third person helped one (P968).',
   'Motion sickness is named by nine players (N156, N306, N676, P302, P441, P957, P968, P985; N927 can hardly play because of the bobbing). Reasons they give: blur (N156), a view that is too near (N306), the climbing in one lab (N676). Third person is the advice of three (P302, P957, P968); P985 still felt sick after an hour with it. P302 adds: a window instead of the full screen, more frames, a brighter picture, a slower mouse.'),
(K,'| Chests | names since 0.13; "all to chests" | signs or icons on chests wanted (P549) |',
   '| Chests | own name or a coloured sign for each (names since 0.13; P549 praises it, P302 tells of own pictures on chests in July 2022); "all to chests" | a chest can\'t be made larger (P302) |'),
(K,'| Take all from a chest | W in the open window; a trap, since W is also "walk" | – | N684, N995 |',
   '| Take all from a chest | Q and W in the open window (N995; N684 names W for the bag of a pet); a trap, since W is also "walk" | – | N684, N995 |'),
# achievements in custom games
(D,'**How often:** 9 in all (N10, N541, N631, P498, P549, P562, P563, P660).',
   '**How often:** 7 name it outright (N10, N541, N631; in good ones P498, P562, P563, P660); two more plan their play round it (P706, P930).'),
(D,'| Peaceful creatures in the normal game, with achievements | P549 |','| A calm way through the normal game, without being killed all the time, achievements kept | N541, P170 |'),
# story length July 2020
(O,'| The story of July 2020 | 15 to 60 minutes (N12, N6) | players |','| The story of July 2020 | 15 to 60 minutes (N12, N6, N24, N25); in a hurry 6 (P42) | players |'),
(G,'15 to 60 minutes (N12, N6; 09).','15 to 60 minutes (N12, N6, N24, N25; 09); one ran through it in six (P42).'),
(D,'30 dollars for a story of 15 to 60 minutes (N6, N12).','30 dollars for a story of 15 to 60 minutes (N6, N12, N24, N25).'),
# wrong labels
(L,'(P567 is even a bad review that tells it)','(even a bad review tells it: N567)'),
(L,'(P427, P630 in a bad review, P705, P951, P560 for later)','(P427, N630 in a bad review, P705, P951, P560 for later)'),
(L,'**How often:** about 15 (P262, P270, P285, P619, P720, P938).','**How often:** about 15 (P270, P285, P418, P619, P720, P938).'),
# bag, pets
(D,'Home after each quarter of an hour (N632).','One must go home again and again to empty the bag (N632).'),
(D,'**How often:** 5 bad ones that are mainly about it (N675, N684, N709, N729), about 6 in good ones (P680, P699, P844, P930).',
   '**How often:** 7 bad ones: pushed or blocked (N675, N684, N828), vanished (N709, N729), named among other faults (N410, N525); 5 good ones (P588, P680, P699, P844, P930). N684 wrote its bad review for the pets alone.'),
# updates: repair costs came with 0.7
(P,'| 0.7, 26 Feb 2021 | comfort, new things to make | survival values | news 2021-02-26 (list only on the web) |',
   '| 0.7, 26 Feb 2021 | comfort, new things to make | "a few changes made to the overall survival aspect"; most likely the new repair rule belongs here: parts of the same animal instead of quartzite for all (first complaints on 10 and 18 March, before 0.8: N96, N100; told in full by N113) | news 2021-02-26 (list only on the web) |'),
(P,'| 0.8, 30 Mar 2021 | **photo mode**, passwords | repair costs rose, much anger (N96, N98, N100) | news 2021-03-30 |',
   '| 0.8, 30 Mar 2021 | **photo mode**, passwords | shared screens in a group changed, some animals changed; list only on the web | news 2021-03-30 |'),
(D,'| 0.8, March 2021 | repair with parts of the same animal, higher cost (N96, N98, N100, N113) |',
   '| 0.7, February 2021 (the update is our conclusion from the dates of the reviews) | repair with parts of the same animal, higher cost (N96, N100, N113) |'),
(D,'| 0.13, May 2022 | raids without a switch, weapons weaker, armour "tissue paper" (N98, N257, N265, N282) |',
   '| 0.13, May 2022 | raids without a switch (N282), armour "tissue paper" and weapons weaker (N98, whose text is of 2022; N257), saves that don\'t load (N257, N265) |'),
# building refund
(G,'Early players lost most of the material by that (N115); later all comes back (P418, P419).',
   'In the early years a part of the material was lost by that (P102, March 2021; "huge material losses", N115); in 2023 all comes back (P418, P419).'),
(Q,'| Material back after tearing down | great loss: N115 (2021) |','| Material back after tearing down | a part is lost: P102 (March 2021); great loss: N115 (first written in 2021, changed after 1.0) |'),
(C,'in 2022 one also loaded them by hand, with acorns (N297)','one also has to load them by hand, with acorns (N297)'),
# minecraft price
(T,'endless building, half the price (N18, N109).','endless building (N18), and cheaper: 25 dollars against 30 in 2021 (N109).'),
# content
(C,'a mechanical arm for him who has held all MIX.Rs (P560)','a mechanical arm for those who have held all MIX.Rs (P560)'),
(C,'| Sour | sour candy (guess) | – |','| Sour | sour candy (P611: all four tastes come from candies and salt crystals) | – |'),
(C,'| Koi | longer moment for the perfect block; the target loses defence | tier 2 | P498; news 2024-10-28 |',
   '| Koi | longer moment for the perfect block; the target loses defence | tier 2, light (N684) | P498, N684; news 2024-10-28 |'),
(C,'| Crusty Roly Poly | every block fills the stun bar; chance to mend the shield | heavy (guess) | news 2021-10-20 |',
   '| Crusty Roly Poly | every block fills the stun bar; chance to mend the shield | tier 3; heavy (guess). For P492 it is all one needs up to the end | news 2021-10-20; P492 |'),
(C,'| Roly-poly | not said | not said | rolls up (guess) | Crusty Roly Poly suit | news 2021-10-20 |',
   '| Roly-poly | not said | comes with the waves of a Super MIX.R (N831) | rolls at people like a truck (N831) | Crusty Roly Poly suit | news 2021-10-20; N831 |'),
(C,'pebble foundation, scaffold, "cement" steps (P415) |','pebble foundation, scaffold, blocks of ash° (P611), "cement" steps (P415) |'),
(C,'| BURG.L chips | number not found | shop goods |','| BURG.L chips | number not found; one lies in the red anthill, one hangs on a riddle task "Grave Robbery" (title only) | shop goods; what each opens: 03, section 3 |'),
# gameplay
(G,'| Riding | none (P844, N745) | – |','| Riding | none (P844, N745); but one can climb on a peaceful ladybug and be carried about, without steering (P94, P147, both 2021) | – |'),
(G,'dew on grass blades in the morning, drops from juice boxes and cans, water container, canteen |','dew on grass blades in the morning, drops from juice boxes and cans, water container, canteen; water dispensers in the labs since 1.0 (P288) |'),
# story
(S,'| 9. The way home | Bring Wendell to the machine called SPAC.R (N525).','| 9. The way home | Wendell leaves a tape named "Goodbye" on his own wrist device (news, 2022-10-28). Bring Wendell to the machine called SPAC.R (N525).'),
# developer
(O,'| Developer | Obsidian Entertainment. "a small team" in its own words; the head count was not found | Steam; news, 2020-11-10, 2021-05-28 |',
   '| Developer | Obsidian Entertainment. "a small team" in its own words; the head count was not found; a player has heard of only a handful of people (P288) | Steam; news, 2020-11-10, 2021-05-28; P288 |'),
# mutations
(P,'| Lil Fist | strong bare hands, sure second blow at the top step | news 2023-05-03 |',
   '| Lil Fist | strong bare hands, sure second blow at the top step | news 2023-05-03 |\n| Blade Master° | fight much with swords, then swords hit harder | P703 |\n| One for critical hits, no name given | hard to find out without a wiki | P404 |\n| One for kills with a staff, no name given | – | news 2022-10-05 |'),
# music
(M,'| Strong foes | the music changes as soon as a fight starts; the ear knows before the eye | P260 |',
   '| Strong foes | the music changes as soon as a fight starts; the ear knows before the eye | P260, P611 |'),
# sources
(Q,'Twelve web searches were made; they show only titles and addresses.','Fifteen web searches were made; they show only titles and addresses.'),
(Q,'| https://en.wikipedia.org/wiki/Grounded_(video_game) | article | – |',
   '| https://en.wikipedia.org/wiki/Grounded_(video_game) | article | – |\n| https://www.shacknews.com/article/119581, https://www.shacknews.com/article/120204 | "All BURG.L chip locations", "All mutations and perks" | – (no number in the title) |\n| guided.news; gamerguides.com | a BURG.L chip in the red anthill (German title); riddle task "Grave Robbery" | 02 |'),
(Q,'translations are ours.\n','translations are ours. **Dates:** Steam keeps the day of the first writing when somebody changes a review later, and the copy has no date of change. So a date beside a review tells only when it was begun. Proven to be later in text: N1 (names Grounded 2), N10 and N115 (after 1.0), N98 (2022, not March 2021), N297 (after Playgrounds, November 2023), P34, P45, P51, P288 (parts of 2023).\n'),
])
