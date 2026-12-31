import glob,re
B='/home/claude/gmwork/games/073-peak/'
bad=0
def f(n,pairs):
    global bad
    p=glob.glob(B+n)[0]; s=open(p).read()
    for a,b in pairs:
        c=s.count(a)
        if c!=1: print('!!',n,c,a[:90]); bad+=1; continue
        s=s.replace(a,b)
    open(p,'w').write(s)

# ---------- 09
f('09-*.md',[
('For small subjects every hit was read, and only fitting ones are counted ("read").','For small subjects every hit was read, and only fitting ones are counted ("read"). These hand counts were made a second time on 31 December 2026 with wider lists; the numbers below are the new ones, and the reviews behind each stand in `_work/notes.md`.'),
('| 5 | No choice of map | part of 4 | read | Partly |','| 5 | No choice of map | about 18 (2 %) | read | Partly |'),
('| about 40 (4 %) | read | Yes |','| about 44 (4 %) | read | Yes |'),
('| 8 | Dead players only watch | about 17 (2 %) |','| 8 | Dead players only watch | about 22 (2 %) |'),
('| about 42 (4 %) | read | Partly |','| about 57 (5 %) | read | Partly |'),
('| 10 | One mistake ruins the rest | not counted | read | Yes |','| 10 | One mistake ruins the rest | about 24 (2 %) | read | Yes |'),
('| 14 | No strangers to play with | about 21 (2 %) | read | Yes, by design |\n| 15 | Dull or too hard alone | about 22 (2 %) | read | Yes |\n| 16 | Gloom','| 14 | Alpine: storm after storm | about 22 (2 %) | read | Yes |\n| 15 | No strangers to play with | about 22 (2 %) | read | Yes, by design |\n| 16 | Dull or too hard alone | about 38 (3 %) | read | Yes |\n| 17 | Gloom'),
('| 17 | Fog and waiting | about 17 name the fog as a fault |','| 18 | Fog and waiting | about 18 (2 %) name the fog as a fault, 10 the waiting for weather |'),
('| 18 | Nothing is explained | about 18 (2 %) |','| 19 | Nothing is explained | about 29 (3 %) |'),
('| 19 | Makers\' tone','| 20 | Makers\' tone'),
('| 20 | Size of the game on the disk | 12, all','| 21 | Size of the game on the disk | 13, all'),
('| 21 | Motion sickness | about 6 |','| 22 | Motion sickness | about 6 |'),
('**How often:** read in N321, N491, N518, N530, N586, N1009, P191 and more; not counted alone.','**How often:** about 18 bad reviews want to choose, change or re-roll the map (N288, N432, N491, N518, N530, N548, N586, N751, N977, N1009 and others); P191 says it on the good side.'),
('**How often:** about 40.\n','**How often:** about 44.\n'),
('**How often:** about 17 bad reviews.\n**Why:** revival','**How often:** about 22 bad reviews.\n**Why:** revival'),
('**How often:** about 42.\n','**How often:** about 57 name slipping, a grip that fails, wrong fall damage or clumsy control.\n'),
('**How often:** not counted; read in N965, N501, N1069, N255, N279, N488.','**How often:** about 24 (N1, N207, N255, N279, N371, N488, N501, N508, N553, N965, N1069, N1076 and others).'),
('### 14. "I have no friends" for this\n**How often:** about 21 bad reviews','''### 14. Storm after storm in the Alpine
**How often:** about 22 bad reviews, from every period: 1, 7, 2, 6, 5 and 1. Seven of them say that a shelter does not help (N33, N202, N257, N490, N814, N852, N895). On the good side P478 dreads days with Roots and Alpine together.
**Why:** the snow storm pushes you and cools you fast, so you must hide. But the cold reaches players inside cracks and behind rock: N490 froze two metres below the ground while a figure standing knee-deep in a ditch felt nothing (translated). The next storm comes before you have climbed on: "about once a minute" (N106), or "every 20 seconds" as it felt to N809. From Ascent 5 the cold night comes on top (N809, N905). N934 finds the storms thicker near the top than a year before (translated).
**Voices:** "alpines storms happening either every minute or in under 10 seconds after the last one happened" and "storms go through structures" (N895). "the fucking wind has no cooldown" (N720). "CANT EVEN CLIMB PROPERLY STORM AFTER STORM" (N1077, December 2026).
**What changed:** no patch note speaks of the storm's strength or its pauses. Only its picture was softened in the photosensitive mode (news 2026-09-14), and holding still on the wall in a storm no longer gives stamina back (news 2025-12-01).
**For a new game:** a shelter must really shelter, and must be seen to: a sign on the screen says "covered". After each storm comes a fixed pause, long enough to climb to the next shelter.

### 15. "I have no friends" for this
**How often:** about 22 bad reviews'''),
('### 15. Alone it is empty or unfair\n**How often:** about 22.\n','### 16. Alone it is empty or unfair\n**How often:** about 38. More than half of them simply find it dull without friends (own estimate from the reading); the rest name unfair dangers, no second chance or badges that need others.\n'),
('### 16. Pulled by a frog','### 17. Pulled by a frog'),
('### 17. Hurry up, then wait\n**How often:** about 17 name the fog as a fault; waiting for weather is named by N33, N89, N106, N227, N291, N1067, N1072.','### 18. Hurry up, then wait\n**How often:** about 18 name the fog or its time limit as a fault. Waiting for weather or night is named by 10: N33, N89, N99, N106, N227, N265, N291, N977, N1067, N1072.'),
('### 18. Nobody tells what a thing does\n**How often:** about 18.\n**Why:** names only.','### 19. Nobody tells what a thing does\n**How often:** about 29 miss help: with things, with the route or with the first steps.\n**Why:** N742 found no word on what a thing does; P319 saw a short text on each, which often leaves out the effect (translated).'),
('### 19. Tone, a hat','### 20. Tone, a hat'),
('### 20. From 2 to 15','### 21. From 2 to 15'),
('**How often:** 12, all since 22 October 2026.','**How often:** 13, all since 22 October 2026.'),
('### 21. It makes some','### 22. It makes some'),
('about 6 bad and 9 good reviews name it.','about 6 bad and 9 good reviews name it (P985 speaks of vertigo as part of the thrill).'),
('- No pause online or, at first, alone: 10 reviews (N227, N186, N606).','- No pause: 10 bad reviews (N89, N186, N227, N276, N414, N463, N521, N588, N606, N1023). Online there is none. Alone the pause stops the game since 21 July 2025 (news), yet N276 (September 2025), N414 and N463 still miss it alone, and N588 slid off a ledge behind the open menu in March 2026. N606 paused near the top on Ascent 5, fetched a delivery and came back to cold, hunger and fall damage (translated; whether alone or online is not told).\n- Condors in the Caldera since 2 September 2026: 6 bad reviews (N678, N934, N975, N1021, N1053, N1067) and P980. They carry you up again and again, the nest stands on burning rock, and without the right thing there is no safe way down. P843 finds the birds interesting.\n- Only four players: 4 bad reviews (N384, N432, N449, N658); on the good side P261, P270, P290, P354 and P459 say that more needs a mod or wish for more.\n- The Scoutmaster: at least 5 bad reviews feel punished for climbing well or for their own way (N143, N235, N546, N550, N761). N51 and N300 met him only because of a faulty start or a reconnecting friend 300 m away.'),
('"Now if you have friends','"Now if you have friends'),
])
# ---------- 11
s=open(glob.glob(B+'11-*.md')[0]).read()
s=re.sub(r'\b09-(1[4-9]|2[01])\b',lambda m:'09-%d'%(int(m[1])+1),s)
open(glob.glob(B+'11-*.md')[0],'w').write(s)
f('11-*.md',[
("can't hit through walls, and leaves the same player alone for a minute.","can't hit through walls, and leaves the same player alone for a minute. A beast that carries you off sets you down only where a safe way leads back (the condors among the smaller points in 09)."),
('\n## On phones','''
### 21. A shelter shelters
Answers 09-14. Whoever stands behind rock, in a crack or under a roof gets a dry hood on the figure and feels nothing of the storm; the program tests it the same way everywhere. A storm is heard ten seconds before it comes and is followed by at least one and a half quiet minutes. The hard steps make storms longer, never the pause shorter.

### 22. A chaser who does not kill
Answers the smaller points in 09 (the Scoutmaster). Who runs far ahead is not thrown off the mountain. A tired old dog comes, lies down on the rope and will not move until the others are near.

## On phones'''),
('because players change such games anyway (P230 names a mod for 20)','because players change such games anyway (P230 names a mod for 20) and some ask for it (the limit of four among the smaller points in 09)'),
('late porting broke saves (news 2026-10-02).','late porting broke saves (news 2026-10-02). Badges and progress must go along to every device; in Peak they stay behind on Steam (news 2026-10-22). Every player gets a full save, not only the host.'),
])
# ---------- 08
f('08-*.md',[
('**How often:** 27 name ghosts or skeletons.','**How often:** 27 by the list. A wider list gave 36 hits; all were read, and 16 speak of dead friends who stay as ghosts, nearly always as help or fun.'),
('| 27 (2 %) | 9 of 14 |','| 27 (2 %) | 16 of 36 in a wider list |'),
])
# ---------- 01
f('01-*.md',[
('| The higher difficulties','| The higher difficulties') if False else ('| Empty bar | You lose the wall and fall | P394 |','| Empty bar | You lose the wall and fall | P394 |\n| Trees | Treetops in the Tropics can be climbed; through the firs of the Alpine you fall | N33 |'),
('**The campfire is a pause.**','**The campfire is a pause.**'),
('4. The trick:','4. **Going on without the host:** everybody who was in the climb has a save and can go on as host. But only the host\'s save holds the whole state of the world, so things around the fire may be wrong (news 2026-10-02).\n5. The trick:'),
('5. The save remembers','6. The save remembers'),
('it must be put on the ground or held to take things out (N511).','it must be put on the ground to take things out (N511); since July 2025 it can also be held in the hand with a button (news 2025-07-22).'),
('and Ancient Luggage (news 2025-06-17). Since August 2026','and Ancient Luggage (news 2025-06-17). N1053 tells of a last hope: one friend dead, one fainted, a third of the bar left, and the gamble on such an "ancient chest" won (translated). At the end of the Caldera one piece of luggage surely holds better things (news 2026-09-02). Since August 2026'),
('| news 2026-08-13, 2026-08-18, N834 |','| news 2026-08-13, 2026-08-18, N834, N771 |'),
('but jumps free when you change the pocket (P858, P1080)','but jumps free when you change the pocket and pulls again as soon as it is thrown (P858, P1080). A bad throw drags you along, and mud does not slow it (N771). Cooked it is food (`02`)'),
('Poison stops at 50 % |','Poison stops at 50 %. Only one at a time since July 2025 |'),
('| news 2025-06-18, P30 |','| news 2025-06-18, 2025-07-21, P30 |'),
('| Mandrake | Looks like','| Skeleton scout (a player revived by the Book of Bones) | Zombies attack it since November 2025; spiders, flytraps and arrow traps spared it until 13 August 2026 | Beware of arrow traps most | news 2025-11-06, 2026-08-13 |\n| Mandrake | Looks like'),
('Hide; have a way down | news 2026-09-02, N1067 |','Hide; have a way down. It can take you up again and again (N934, N975) | news 2026-09-02, N1067 |'),
('| Friends join by Steam invitation','| Players on Steam and on consoles can play together by room code. Badges and progress do not move from Steam to a console. Mods do not work with console players in the game, at best those that only change your own side | news 2026-10-22 |\n| Friends join by Steam invitation'),
('| Mods (changes by players) allow up to 20 players | P230 |','| Four players at most. Mods (changes by players) allow up to 20 | Steam; P230 |'),
('| Statue rule |','| Clean replacement (**not for ours:** statues, bone book, dagger and amulet that raise the dead) | Lost climbers are found by a rescue drone at the next camp | own idea |\n| Statue rule |'),
('- Things explain only their name and keys; effects must be tried (P424).','- Things show their name and keys; what they do must be tried (P424).'),
('P319 saw a short text on each thing, but often without its effect.','P319 saw a short text on each thing, but often without its effect (translated).'),
('Do','Do') if False else ('| Tenderfoot | No time limit by fog,','| Tenderfoot | The easiest. No time limit by fog,'),
('no zombies. All badges can be earned | P282, N207,','no zombies. All badges can be earned. By N541 the Scoutmaster comes only from the normal step on (one player\'s word, translated) | P282, N207, N541,'),
])
# ---------- 02
f('02-*.md',[
('- Not','- Not') if False else ('| Ancient Idol, golden Bing Bong | Heavy gold from the Mesa tomb.','| Ancient Idol, golden Bing Bong | Heavy gold from the Mesa tomb. Picking it up halves the bar (N222); dropped, it bounces away (N720).'),
('It must be thrown into the Kiln for a badge (P1011) | A heavy trophy |','It must be thrown into the Kiln for a badge (P1011, P164): an offering to a volcano, not for ours | A heavy trophy that is carried home |'),
('N22, N639, N994, N1042.','N22, N222, N639, N720, N994, N1042, P164.'),
('answers yes-or-no questions since September 2025 (news','answers yes-or-no questions since September 2025, which is fortune-telling as a joke and **not for ours** (clean replacement: a toy that only repeats what a friend said last) (news'),
('**Not for ours:** strange mushrooms that change the senses, eating friends, and pork sausages.','**Not for ours:** strange mushrooms that change the senses, eating friends, sausages and what looks like bacon strips in a pocket of picture 012 (pork, a guess).'),
('helpful: extra stamina, endless stamina, cannot be hurt, wind walking.','helpful: extra stamina, endless stamina (since 13 August 2026 it no longer fills the bar; it stops the loss, lets the bar refill while you climb and lets you climb even with an empty bar), cannot be hurt, wind walking.'),
('it only stops the loss | A song','it only stops the loss and lets it refill | A song') if False else ('| fly over','| fly over') if False else ('| When | What |\n|---|---|\n| 17 to 24','| When | What |\n|---|---|\n| 17 to 24'),
('| August 2025 | Mesa, then softer Mesa;','| August 2025 | Mesa, then softer Mesa; fog no longer rises from the Caldera on, and a little slower in the Tropics;'),
('| August 2026 | Gloom, Citadel, amulets, Ascent 8; three rounds of weaker frogs |','| August 2026 | Gloom, Citadel, amulets, Ascent 8; revival allowed again on Ascent 7; two rounds of weaker frogs; endless stamina weakened for every source (13 August) |'),
('| Bookworm | Read all 8 pages of the Scoutmaster |','| Bookworm | Read all 8 pages of the Scoutmaster. Since July 2025 they come in order, wherever you are, with a chance on every climb; not in custom runs |'),
('| not seen (P164, N1034) |','| not seen (P164, N1034, news 2025-07-21, 2026-04-22) |'),
('| Medieval History | Ring 5 bells, by P1010; tied to Gloom and Citadel | not seen (news 2026-10-06) |','| Medieval History | Ring 5 bells (P1010); the bell towers stand in the Gloom and are hard to find (N287) | not seen (news 2026-09-28, 2026-10-06) |'),
('fly over the canyon of the Mesa |','fly over the canyon of the Mesa (N180 got it wrongly after a cannon shot on the first level) |'),
('| Rule Zero | Free the Scoutmaster | search title only |','| Rule Zero | Free the Scoutmaster (P1026 counts this among the badges earned); perhaps the same as the badge for "collecting all gems" of N920 (guess) | name in a search title only |'),
('| Rule Zero (search title only) |','| Rule Zero (name in a search title only) |'),
('a tomb with a maze |','a tomb with a maze, whose hidden entrance is open on half of the days since 27 August 2025 |'),
('news with the dates shown, 2025-06-18 (temple),','news with the dates shown, 2025-06-18 (temple), 2025-08-27 (tomb),'),
('| Checkpoint Flag |','| Checkpoint Flag |'),
])
