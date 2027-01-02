# Notes 038 P.T. (Silent Hills)

## State (keep up to date)
- 2026-12-25: started. Folder was empty (no earlier work).
- Plan: 1 identity -> 2 sources -> 3 player reviews -> 4 pictures -> 5 files 00-12 -> 6 second reading -> 7 check.
- Tool tip: page texts are saved in _work/pages/. Bash output above 30 KB gets cut: read long pages with Read or sed.

## Facts with source
### Wikipedia "P.T. (video game)" (read 2026-12-25)
- P.T. = "playable teaser". Dev Kojima Productions under pseudonym "7780s Studio"; publisher Konami Digital Entertainment; directors Hideo Kojima + Guillermo del Toro; composer Ludvig Forssell; Fox Engine; PS4 only; 12 Aug 2014; single-player; free.
- Announced at Gamescom 2014 as demo of an unknown horror game. Sept 2014: Sony says over 1 million downloads (IGN Moriarty 1 Sep 2014).
- First-person; L-shaped corridor, bathroom, staircase/cellar room. Only walk + zoom. No defence against ghost Lisa. Being caught = loop restarts.
- Plot: concrete room, radio reports familicide (+ 2 similar cases); bathroom lock-in -> flashlight, foetus in sink; paper bag talks; fridge hanging from ceiling, baby crying; Swedish radio message (War of the Worlds 1938); red loop, blurred, faster, infinite corridor; hole in wall -> woman stabbed; foetus: "ten months back" lost job, drink, wife cashier, manager; "204863"; fake crash; final loop with torn photo; phone "You've been chosen"; ending cutscene, Norman Reedus, "new toys".
- Kojima: meant to take at least a week; players finished within hours. Corridor chosen instead of "a ruin" so that it works for every "cultural background". Avoided gore; "genuine, thoughtful and permeating" fear. Not a demo of Silent Hills.
- Hacker (Lance McDonald, 2019): from flashlight on Lisa is attached behind the player; unused scene headless corpse in bath tub; player model is Reedus all the way; outside map of Silent Hill incomplete.
- Awards: GameSpot Game of the Month Aug 2014; Giant Bomb Best Horror Game 2014; Bloody Disgusting FEAR Awards Scariest Game; NAVGTR Innovation in Game Technology 2014; Polygon GOTY #10; Slant #8.
- Puzzle criticism: Klepek (Kotaku) "exercise in frustration"; Digital Spy final puzzle "source of frustration".
- Removal: off PSN 29 Apr 2015; from May 2015 not re-downloadable; consoles on eBay >1000 USD.
- Remakes: Project Spark (24 Oct 2014); Qimsar PC remake (Jul 2018, stopped by Konami 13 Jul 2018, internship offered); Radius Gordello UE4 + VR (4 Jan 2019, pulled same month); Half-Life: Alyx mod by Ambient (30 May 2020); PS5 blocked; Oct 2026 native PC port by Lorean Xavier (C++/Vulkan; needs own PS4 data; RT light, DLSS/FSR/XeSS; keyboard+mouse; key bind for the word of the mic puzzle).
- 7780s = area of Shizuoka prefecture in km2 (Shizuoka ~ "quiet hills").
- Influenced: Layers of Fear, RE7, Visage, Allison Road, The Park, MGSV Easter eggs, Death Stranding DC Easter egg; OD seen as spiritual successor.

## Reviews read (count honestly)

## Sites that refused

## Next

### silenthillmemories.net (independent fan site; read 2026-12-25) - VERY GOOD: walkthrough, script, trivia, soundtrack, info, screens
- Saved pages: _work/pages/silenthillmemories* (pt_walkthrough, pt_script = full spoken + written text, trivia, soundtrack track list, info = credits of ~24 names).
- Silent Hills officially cancelled 27 Apr 2015. Junji Ito worked with them on Silent Hills. Official site www.konami.jp/pt
- Four points of interest: clock cabinet, phone cabinet at corner, bathroom, radio cabinet in foyer; exit door at foot of stairs.
- Photo fragments (6): plant pot; floor by clock cabinet; corner near teddy bear; behind right pillar after bathroom near ceiling; bottom of stairs near exit; options menu brightness screen (R3). Optional, not needed to finish.
- Crash screens texts (black1, black2, grey flipped, red, yellow, white "J.").
- 204863 = Kojima's birthday 24 Aug 1963. Radio drama = War of the Worlds 30 Oct 1938.
- MGSV Easter eggs: Lisa decoy; radio at Angola-Zaire; tape "204863"; "PT" on command platform.
- Soundtrack: unofficial rip 18 tracks 47:55; BGM 01-11; vinyl TM-001 2019-07-12.
- Japan Times interview 2014-09-26 (Kojima at TGS): quotes on fear, no information, no action button, ordinary main character; no music but little noises.
- PlayStation.Blog 2014-10-31 survival tips + official clue poem in order ("I walked till I stood one pace before Jack ... I thought I heard a phone ring. You've been chosen.").
- Pictures: c001-c049 fetched from there, all looked at (sheets 01-09): nearly all good. c045 logo, c046 forest (same as c047 without logo -> drop c046), c049 collage of 6 fragments.

### Lorean Xavier's native PC port, open source (GitHub LoreanXavier/pt-pc; README, docs/lua_api.md, docs/modding.md, docs/formats/voice.md, tools/walkthrough.py, src/game/nazo.*, floor_level.*, sound_captions.cpp) = best source for the REAL inner rules. Facts only, no code to be copied. Rebuilt from PS4 behaviour, checked against shadPS4.
- Internal loop order ("floors"): f000 start room -> f010 -> f005 -> f020 -> f030 -> f040 -> f060 -> f050 (pass 1) -> f050 (pass 2, repeats until photo gouged) -> f070 -> f080 (fridge) -> f090 (HELLO, repeats until solved) -> f100 -> f110 (red maze A,B,C, peephole) -> f120 (glitch, fake crash) -> restart in start room -> f160 (last loop, repeats until true end) -> ending. So 14 hallway loops + min. 1 repeat.
- 5 internal puzzles ("nazo"): XMark (gouge), Hello, Peephole, Photo, TrueEnd. Photo pieces can be collected from f020 on. Zoom must be HELD 2 s to collect/answer; peephole hold up to 34 s; releasing R3 during the peephole scene cancels it.
- Lisa ("ocho") state per loop: none; f050 pass 1 = Chase (steps behind), f050 pass 2+ = KillChase; f090 and f160 = Warp (appears after hidden wait 40-89 s, then dash). Killing = "look back" armed.
- HELLO: letters move over one by one, each time a letter goes out of view and back (L, E, H, L ... then O!).
- TRUE END exact rules: (a) exactly 10 footsteps between two stand-stills -> laugh; (b) mic hears word "Jack" -> laugh; any order. Then 10 s later controller vibrates; stand still for full 15 s -> 3rd laugh; moving = failed for this loop (go through door and repeat). 3 s later phone rings; zoom 2 s on phone -> "You've been chosen" -> exit opens.
- Voice grammar in game data holds only one word "Jack" (jh ae k); "Jarith" is nowhere in the data. Voices/US English only.
- Last loop random events: on average once per 30 min (chance per frame 9.26e-06 at 60 fps): half a flash picture (1 of 10 subliminal images), half one of 8 sounds.
- Falling out of the world (y < -70) = death (Lisa kill).
- 7 fake-crash pictures (sh_bug_1-7).
- After Lisa's kill you wake in start room with the talking bag; bag talks once by zoom.
- Saves: game saves when going through doors; no save on last loop; only options.
- Port extras: Museum 107 exhibits, loop browser, Game+, speedrun timer, photo mode, captions for sounds, VR experimental, "survival night" etc. 2.7k stars (2026-12-25).
- Lance McDonald: "1:1 port of the entire codebase" (PC Gamer Oct 2026). Kojima shared it. Harassment -> dev stepped back (mp1st, check).

#### Lisa's exact rules (port src/game/game_objects.cpp; all values as rebuilt there)
- 9 places where she can appear (2 corridors, foyer, bathroom mirror only [seen only in the mirror], 2 outside the windows; those 3 + "stop" ones can't notice you). On HELLO loop 3 places in the first corridor are left out.
- Warp loop: hidden wait 40-89 s (random) -> herald sound -> 8 s -> she appears for 30 s, >5.5 m away and never where the player is looking (or >17 m away), with 1 of 3 voices (short cry, long cry, breath). Notices the player when he is nearer than 4 m (1.7 m at one place) AND faces her within 30 deg -> dash (accelerating) -> within 0.8 m -> KillChase. Not noticed: vanishes, wait again.
- Chase: she is always placed 3.0 m behind the player, turned like him; steps sound while he walks (from 0.5 s), stop when he stops; breath after 2.5 s standing.
- KillChase: running average of the last 180 heading samples; turning more than 105 deg away from it: 1st time only "armed", 2nd time = kill (jump scare). Armed state goes away after 5 s standing still.
- has_killed flag: after the first kill of a session the later look-back/dash only turn into Chase, no second kill (check with other sources!). After the kill the bag in the start room talks when zoomed.
- Fridge: shakes, opens/drips every 2+ s; looking straight up (>=38 deg) under it -> drop effect on lens.
- Player: walk forward 0.5-1.0 m/s, sideways 0.4-0.75, back 0.25-0.5; lens 13 mm on 13.5 mm film height (= about 55 deg vertical, 85 deg horizontal FOV, computed); zoom x1.35; look up 70, down 55 deg; turn max 108.75 deg/s.
- Flashlight: 5000 K, 100 lm, cone 78/30 deg, reach 5 m.
- Fridge/baby/lamp/bag/Lisa = the only 5 moving objects.

#### Loop list with names (port src/game/ui/pc_settings.cpp + archive.cpp) - use this numbering 1-15 in the manual (same as Prima Games guide)
Start room f000 | 1 f010 the radio | 2 f005 lobby door opens (bathroom rattles, roaches) | 3 f020 crying in the bathroom (bang; photo pieces from here) | 4 f030 bathroom door opens a crack; Lisa slams it if you zoom; lobby door slams/opens | 5 f040 Lisa down the hall, lights go out | 6 f060 bathroom open, flashlight, sink foetus, Lisa walks to the bathroom door | 7 f050 pass 1 Lisa follows you, news again | 8 f050 pass 2 X-mark photo (repeats until gouged) | 9 f070 window breaks, unseen footsteps, Lisa walks backwards | 10 f080 bleeding fridge, radio "garden hose", foetus "umbilical cord" | 11 f090 HELLO (repeats) | 12 f100 red hallway, Swedish sermon, man's steps | 13 f110 red maze + peephole + foetus speaks | 14 f120 204863, fake crash | 15 f160 final loop (repeats until true end) | ending cinematic, credits.
- Unused in game data: crash picture "Release the game for free" (sh_bug_3), single radio lines (dial, tap water, look behind you, 204863; also heard inside other broadcasts? check), 2 radio riddles, 3 radio lines (Your son / Send him to heaven / Murderer!), 3 music pieces, body in the bath tub model.
- 10 flash texts (subliminal verses: IT 2, DE 2, PT 2, JA 2, EN 2).
- Sounds: baby laugh/cry (many), Lisa breath/cry/laugh/steps, heavy man steps loop 12, door knock/hit/creak/slam, clock bell, phone, heartbeat, house creak, radio noise, light on/off, window break, soft chime = puzzle solved, low tone (HELLO), deep pulse = stand still.
- Original picture: 55 deg vertical (85 across), 2048 px shadow maps, screen-space AO + floor reflections, camera+object motion blur, DOF, curved lens with colour fringing, lens-flare ghosts, film grain, camera leans with the head; flashlight follows the head.
- Museum of the port counts 107 exhibits.

## Reviews read - Metacritic (www.metacritic.com/game/pt/user-reviews, read 2026-12-25)
- User score 8.8 from 434 ratings: 376 positive (87%), 33 mixed (8%), 25 negative (6%). No critic score. 56 written reviews, 50 on the page I could open, 46 readable (4 hidden as spoilers). READ: 46.
- Points (rough count of 46): scariest game/demo ever ~24; graphics/lifelike ~16; sound ~10; atmosphere ~12; free/quality for free ~4; sad about cancellation/Konami ~10; end puzzle too cryptic/needs internet ~8 (scores 10..6); no explanation = good ~3; randomness ~1; played with friends, screaming together ~5; couldn't finish/stopped out of fear ~3; one-button controls limiting, encounters lose scare after few times ~1; not that scary/scripted ~1; short ~2; economy of place: one corridor never boring ~2; doubts whether loop would carry full game ~1; bought PS4 for it / can't replace console ~1; PC port 2026 thanks ~1.
- Quotes: "Not terrible in a simple way, but terrible as in anyone without the internet to help is not going to figure them out." (7/10, Aug 2014) | "an awfully obtuse last 'puzzle' that takes the wind out of its sails" (6/10, Sep 2014) | "I know they were trying to make it overly complicated, but bad design is still bad design." (9/10, Aug 2014) | "you'll only experience one corridor but the game is designed in such a way that it never feels repetitive or boring" (10/10, Sep 2014) | "a staggering lesson in economy of gameplay, and place" (same) | "The one-button controls felt limiting in a bad way, the encounters lost their scare after a few times" (7/10, Aug 2014) | "It doesn't inundate you with lots of stuff to scare you, but keeps it simple." (9/10, Feb 2015) | "I had to restart it like 3-4 times, because my heart was racing so fast" (10/10 Dec 2015) | "scary mostly because of its use of atmosphere over jump scares" (10/10 Jan 2015) | "everything was very scripted moment-to-moment rather than depending on my actions or errors" (7/10, Mar 2025) | "I liked everything about it except for the impossible solutions to the puzzles at the end." (6/10, May 2015) | "I really do hope the game will be more than just this concept recycled over and over" (9/10, Apr 2015) | "So frightening my partner, who also screamed out loud with me, had to walk me to the toilet." (10/10 Sep 2014)
- RAWG (rawg.io/games/pt): 246 ratings: 157 exceptional, 53 recommended, 16 meh, 20 skip. Backloggd: avg 4.2/5, 9.2K ratings, 17K plays, 1K reviews (robots forbid reading the list), average time 1 h. IMDb 9.2/10 ~2.5K (via search result only).

## Sites that refused
tcrf.net (robots), legacy.prod.metacritic.com, imdb.com (robots), gamespot.com, mobygames.com, giantbomb.com, howlongtobeat.com (robots), glitchwave.com (robots), pushsquare.com, arstechnica.com (robots), backloggd review lists (robots), github.com tree pages (robots; raw files open).

## Press pieces read (own words + short quotes)
1. GamesRadar "purest horror game around" (Aug 2014, updated after cancellation) https://www.gamesradar.com/why-pt-first-real-horror-game-years-and-best-game-ps4 : lasted only 30 min in first sitting; most horror games are games first with horror as garnish, P.T. is the reverse; loop focuses senses on every small change; every exit is relief, every return foreboding; no defence, no attack, "your only mechanic of interaction being closer investigation"; eyeball maze message = stop running and look; last puzzle never really understood -> "it has become its own urban myth"; some criticise linearity + obtuse puzzles. Quote: "making even the smallest difference alien, significant, and desperately ominous".
2. NME (19 May 2022) https://www.nme.com/features/the-irrefutable-horror-of-p-t-3229290 : "with no weapons or even in-game hands, all you can do is look and look closer"; everyday relatable house; loops on rails, small random things (Lisa behind window glimpsed once); "a steady drip of fear", breaks between; end sequence "feels like trying to hack your way into a safe"; Resident Evil Village House Beneviento corridor = nod; Visage, Layers of Fear.
3. gaming.net review 9/10 (updated 2 Apr 2026) https://www.gaming.net/reviews/p-t-review-playstation/ : 20-minute walking simulator; random moments = replay; calls Visage, MADiSON, Layers of Fear heirs; con: more questions than answers. (Note: says "randomly generated", which is not exact - only small events are random.)
Refused: hardcoregaming101.net (robots).
4. Game Developer blog (18 Sep 2014) https://gamedeveloper.com/design/p-t-silent-hills-teaser-game-analysis : L-shaped plan, impossible loop, inaccessible upper floor = question without answer, tight long corridors, player always has his back to a hall/door/window, everyday house = more real, cockroaches; no pattern (light, radio, dark, open door, flashlight, red, changed plan); only move + zoom = powerless; you must look closer against your instinct.
5. BFI (12 Aug 2024) https://bfi.org.uk/features/pt-10-years-hideo-kojima-guillermo-del-toros-horror-micro-masterpiece : no HUD at all; "The player's only available actions are to move and slightly zoom in on things"; headphones in dark; puzzles "wilfully frustrating", "ill-defined"; the missing word HELL = best moment; mass crowd solving on message boards; disguised as indie; pulled after 7 months; RE7/RE Village followers.
6. AV Club/Paste (6 Aug 2024) https://www.avclub.com/pt-10-year-anniversary-look-behind-you-explained : repeated small place makes you focus on details; second radio broadcast "You can't trust the tap water", "Don't touch that dial now, we're just getting started", "Look behind you. I said, look behind you." = confirms you are followed; whisper = Lisa really behind you, visible in the bathroom mirror; criticism: puzzles "so vague that they feel designed for online collaboration instead of individual solving"; reward is a trailer for a cancelled game; some story parts shlocky/tasteless.
7. Kill Screen (29 Oct 2015) https://killscreen.com/pt-turns-corner-horror : the CORNER is the trick, not the corridor: you never see one end from the other; "and then..."; clock, phone, radio each in own alcove; steps down at the end = each loop a little further down; balcony above = watched; reveals themselves "straight out of the horror rulebook".
Refused: whynowgaming.com/wireframe (robots timeout), destructoid.com 403, scan.lancastersu.co.uk 403; dailydot + aol pages 404.
TV Tropes read: trousers joke, gap: 30 fps capped on purpose (Kojima tweet), photo of employee's backyard as store picture, loading symbol = Halo of the Sun hint, Eraserhead baby, Ghostwatch.
Kill Screen extra: bathroom scene = "careful game of presence and absence": handle rattles, stops, door swings open -> empty corridor; "Agency is non-existent - instead, choreography reigns supreme."
8. GamesRadar on hacks: https://www.gamesradar.com/uk/latest-pt-hack-reveals-lisas-highly-distressing-offscreen-behavior/ : balcony Lisa stares, head spasms, body collapses into the ground and disappears; at bathroom door she stands with hands folded (guess of the modder: unfinished rigging). https://www.gamesradar.com/hidden-pt-files-are-unearthing-what-silent-hills-could-have-been/ : models of Lisa + Reedus; ending is real time in engine, not video; 3 walking animations; street objects water tower, bridge, barricade, trees; two unseen monsters in data (one long limb-snake = also in TGS 2014 concept trailer; one large male); paper bag empty.
9. TechSpot 23 Dec 2019 https://www.techspot.com/news/83302-modder-escapes-pt-hallway-explore-streets-silent-hill.html : each hallway = own map with own ID; outside map has no collision; falling out = Lisa kills player (safety net resets game); street several blocks, litter, cars, bridge, dead end at an abyss.
10. TheGamer hidden details https://www.thegamer.com/silent-hills-hidden-details-ps4/ : 7780s = Shizuoka; MGSV radio message with the same murder story; eye theme; Lisa's shadow seen on walls; Lisa behind the start door; body in tub unused; reversed message (doubtful).
11. PopMatters 23 Oct 2014 https://www.popmatters.com/the-labyrinths-of-p-t-and-the-shining-2495599794.html : compares with The Shining: ordinary place, impossible plan, bathroom as heart, number chant; "placing the building blocks for our own self-constructed labyrinth".

## Interviews / maker statements read
- GAME Watch (Japan, 14 Aug 2014) https://game.watch.impress.co.jp/docs/news/662173.html : store picture = back yard of a staff member's house; "P.T." = wanted a teaser you can play; puzzle hard on purpose so people with different languages must work together; expected ~1 week, solved in about half a day; satisfied because people talked via Twitch; "scary because there is no information"; also a test of what Silent Hill on FOX ENGINE could be; had to work badly on purpose so it looks indie = hardest part; "HILLS" plural because fears are plural; staff too scared to test: booth + headphones, the scared ones took the headphones off and asked about graphics details; "scared people make scary things (Hitchcock)"; a game too scary makes people stop - here they may stop.
- Game Informer 13 Aug 2014 (Kojima) "I expected it to take a week to solve ... I was surprised it took less than one day"; dropped graphic and gameplay quality on purpose; 7780s hint.
- Engadget/Joystiq 13 Aug 2014 https://www.engadget.com/2014/08/13/kojima-discusses-collaboration-with-del-toro-for-silent-hills/ : "there are cryptic messages in different languages"; "there's a limit on how scary you can make a game, but in this case we're ignoring that".
- Game Informer 14 Oct 2020 https://gameinformer.com/2020/10/14/looking-back-at-pt-kojimas-silent-hills-game-that-never-was : barely an hour; staying too long in one place -> Lisa; jump-scare compilations popular; >1 million downloads just over two weeks after release; Giant Bomb Best Horror Game 2014, Polygon #10 GOTY 2014; del Toro: "hundreds upon hundreds of designs"; Kojima 2012 told Konami president asked him; "I'm kind of a scaredy-cat".
- ppe.pl (20 Aug 2023, Polish) https://www.ppe.pl/publicystyka/325236/... : fear of what you hear, not see; Reedus said he never played P.T.
- Game Informer 2020, more: Junji Ito 2019: "I never started designing monsters. Nothing exists."; del Toro wanted the game "to be in one location and keep the horror in the player's face"; Kojima 2019: "P.T. is special. Human fear ultimately stems from the unknown" ... "It was a one-off thing, so we cannot reuse that method again."; March 2015 Kojima's name removed; Konami pulled P.T. 29 Apr 2015; Kojima left Dec 2015; remade in Dreams; Allison Road inspired.
- Wikipedia "Silent Hills" (read 2026-12-25) https://en.wikipedia.org/wiki/Silent_Hills : dev from Sept 2012 to 2015; >1 million downloads by 1 Sep 2014; Giant Bomb Best Horror Game 2014; Bloody Disgusting FEAR Awards "Scariest Game"; petition 194,279 signatures by 4 Mar 2016; Konami statement 27 Apr 2015; Cliff Bleszinski declined.
- Game Informer reader discussion 16 Aug 2014 (editor): "beaten a few hours following its release, but no one has been able to figure out exactly how"; list of rumours (10 steps, look in sink, find ghost, say "Hello, Lisa", game paused for an hour); comments not loaded.

## Forum posts read
### Quarter to Three thread 75350 (2014-08..2015-04) https://forum.quartertothree.com/t/silent-hills-from-kijima-and-del-toro-announced-in-pt-demo-for-ps4/75350 - page 1, ~11 player opinions
+ creepy, sound effects and ambience "stellar" (2); "coolest way to announce a game" ; headphones at night; most innovative horror in years; great time solving it together with forums/Twitch/YouTube; "It's the perfect length for an intense 'haunted house' experience", would pay $5 for more such short pieces (2 people).
- "opaque as hell", had to use YouTube; "It felt like a hidden objects puzzle where even the method for interacting with them was hidden from you" ... "more tedious than scary"; stuck in red maze: "the atmosphere was replaced with YOU ARE PLAYING A VIDEO GAME AND YOU ARE BAD AT IT"; Reedus' face takes you out (1).
Refused/blocked: backloggd reviews (bot check), metafilter 403, senscritique 403, grouvee 403, jeuxvideo.com 403, neogaf 403, gamefaqs 403, reddit robots, resetera robots.
### Player blog megabearsfan.net (1 Sep 2014 + 2 comments) - 3 opinions
+ hallway "almost a character in and of itself", layered radio sound, footsteps + swaying = feels like walking, slow and methodical, each loop gives small changes and clues, goosebumps; references not fan service; jump scares later on but used as payoff. - "asinine final puzzle" took ~2 hours; fuzzy wall paintings; worry first person would not suit a full SH game with fights; talking paper bag = "disturbing mixed with the totally WTF".
### AVForums thread 1898454 (UK, Aug 2014..) https://www.avforums.com/threads/p-t-silent-hill-playable-teaser.1898454/ pages 1-5 read = 125 posts, ~70 with a view on the game (about 30 people)
+ sound: "The amazing part about this game is the audio... TV speakers and it still felt like things were behind me"; rear speakers; had to pause because of the sound; headphones off after few minutes; darkness "first game that nails darkness"; near photorealistic; freakier than Outlast/others; fun to watch others get scared / family laughing.
- many turned it off from fear (5+); stuck: walking in circles, did not find the hole in red maze (4+), bathroom "no way out" after 10 min (door opens later) - thought broken; thought the fake crash was the end and stopped (2: "My demo ended with the screen going white, some upside down black text and then it just restarted"); phone will not ring: hours of trying, contradictory advice (8+), one gave up and watched the end on YouTube; "more frustrating than anything else, not knowing how to move the game forward"; 30 fps blur (1); a 12-year-old "underwhelmed", "is that it" (1-2); one would not want a full game like this.
AVForums pages 6-8 read (posts 126-200): 
+ "You're terrified because you're completely defenceless" / earlier SH games never terrified because you can fight; mic-free method of a fan solution works "every time" for one; replay shows different things ("pretty sure some stuff was different"); HELLO/hell wall run "each letter I was screeching ... running back to the phone"; "For basically one hallway and a bathroom, it was dripping in atmosphere."; best lighting in real time, "in places, it's photo realistic"; best demo on PS4 (4); wants spin-off in same style, would pay (3); VR wish (3).
- "If the full game is like this I will be disappointed", 9 hours of this would not be good (3 people); would like a gun (1); stuck, door will not open even when following walkthrough, thinks it glitched, gives up and watches YouTube (2); dies each time from the ghost at the same place (1); final not finished (2).
- 2015: demo pulled: anger; PS4s with the demo on eBay at "stupid prices"; "it's one of the down things about a digital future".
Refused: forums.guru3d.com 403, forum.pieandbovril.com 403, project1999.com 403, officialfan.proboards (robots), fextralife (robots).
12. Polygon 3 Oct 2014 "Why we can't stop talking about P.T." http://www.polygon.com/2014/10/3/6904453/p-t-silent-hills-kojima : two fan researchers put >60 hours in; made so that people of several languages must cooperate; fear lives from keeping facts few: "nothing destroys fear like knowledge"; limits help creativity; "Every aspect of P.T. that might be perceived as a flaw in any other game works because P.T. is short"; horror gets weaker with length; wish: many small weird stories (Twilight Zone form). Flashlight colours never explained.
13. Polygon GOTY 2014 #10 (22 Dec 2014) http://www.polygon.com/2014/12/22/7435249/polygons-games-of-the-year-2014-10-p-t : first finish was on a live stream; "comically obtuse sequence of events"; like a Pixar short: "It's a novella or a short story, not a chapter out of a longer work"; free + new; "accessible, while being really difficult to play alone".
14. Polygon 7 May 2015 http://www.polygon.com/2015/5/7/8564283/... : licences revoked for everyone; "first rare, collectible digital video game"; author guesses less than 0.1% of players saw the ending (guess); Germany: P.T. was a PS Plus exclusive (statement of one user).
Refused: theverge.com (robots), telegraph.co.uk (robots).
15. Polygon 18 Aug 2014 http://www.polygon.com/2014/8/18/6033001/silent-hills-pt-horror-films : 90 minutes with friends; familiar home "the terror of the boring and the familiar morphing"; family pictures drift apart; first-person = no distance; "If you choose to play P.T. then you must play helpless"; jump scares rare enough to keep worth; free + no brand = freedom to experiment. Family trauma + home violence, Eraserhead.
16. Polygon 20 Aug 2014 http://www.polygon.com/2014/8/20/6049367/pt-radio-transmissions-translation-silent-hills : translation of the Swedish radio talk (War of the Worlds "75 years ago", "They are here", "Don't trust the police", "gates to a new dimension will open").
17. Kotaku 2 Oct 2014 (from Famitsu) https://kotaku.com/hideo-kojima-and-shinji-mikami-talk-horror-games-1641562015 : Kojima: "I decided against using a ruin as the stage and had it take place instead in a simple hallway. That way, I didn't have to worry about the cultural background of the player." "I wanted people to experience the fear of not being able to escape in a world where there was almost no information on the screen." Mikami: "A single chair sitting in a white room can often be scarier"; "truly 'pure' horror". Kojima: people easily scared make scary things.
18. Kotaku 14 Aug 2014 https://kotaku.com/the-next-silent-hill-already-has-bonkers-fan-theories-1621737836 : fan theories within two days.
19. Kotaku list 28 Oct 2015 https://kotaku.com/the-10-best-horror-games-1685727700 : "There's no defending the awful puzzles and confusing endgame of P.T., but the first hour ... is an unforgettable experience"; photo-real single hallway.
20. Slant (Dec 2014, #8 of best 25) http://www.slantmagazine.com/features/article/the-25-best-video-games-of-2014/P4 : "In less than 60 minutes, P.T. accomplishes what nearly every horror game prior spend hours never achieving."
21. Digital Spy 22 Aug 2014 http://www.digitalspy.com/gaming/feature/a591627/is-silent-hills-teaser-pt-the-scariest-game-ever.html : one small place, familiar layout keeps you on guard; you cannot really fail/die: ghost puts you back in the same loop; "challenging - and occasionally frustrating"; "the necessity to experiment in a place you're desperate to escape from".
22. Bloody Disgusting FEAR Awards 16 Jan 2015 https://bloody-disgusting.com/news/3324839/... : reader votes: P.T. 1st in one category ("Scariest Game" per Wikipedia), 2nd and 3rd in others.
23. Den of Geek 20 Aug 2019 https://www.denofgeek.com/games/silent-hill-pt-horror-hideo-kojima/ : spread "through the screams of those who had already experienced it"; one million downloads in two weeks (Amnesia took 2 years for a million sales); scares seem organic, though mostly scripted; puzzles "outside the realm of conventional logic"; ghost design "derivative".
24. PopMatters 2 Oct 2014 https://popmatters.com/pt-limits-secrets-community-review : strength comes from limits; "everything you can look at is a potential puzzle piece"; no tutorial; <2 hours with hints "the right length for horror: emotionally exhausting without crossing the threshold into familiarity"; "P.T. ends before you can see the strings that control the monster."

## Similar games - Steam store pages read 2026-12-25
- Visage (SadSquare Studio, 29 Oct 2020; Early Access 2 Oct 2018) https://store.steampowered.com/app/594330/Visage/ : English reviews 85% positive of 4,107; Metacritic 81; $34.99; 21 languages; huge changing house, sanity, no weapons.
- MADiSON (BLOODIOUS GAMES, 7 Jul 2022) https://store.steampowered.com/app/1670870/MADiSON/ : 85% of 1,244; $17.99; instant camera; random events + changing puzzles; 22 languages.
- The Exit 8 (KOTAKE CREATE / PLAYISM, 29 Nov 2023) https://store.steampowered.com/app/2653790/The_Exit_8/ : 93% of 5,360; $2.49; 15-60 min; endless passage; turn back if you see an anomaly; options for camera shake, motion blur.
Refused: rockpapershotgun.com (robots).
- Silent Hill: The Short Message (Konami/HexaDrive, UE5, PS5, 31 Jan 2024, free) https://en.wikipedia.org/wiki/Silent_Hill:_The_Short_Message : Metacritic 52, OpenCritic 31%; >4 million downloads by 23 May 2025; chases criticised as trial and error, themes heavy-handed; first person, no fight.
- Visage (Wikipedia): UE4; mainly inspired by P.T.; sanity falls in dark; limited inventory (5+2), cumbersome handling, bugs criticised. Praise: psychology, audio-visual.
- MADiSON (Wikipedia): Unity, Argentina; started 2016, demo 2017 itch.io >100,000 downloads; Metacritic PC 75, PS5 72; critics: not original, stock noises repeat.
- Layers of Fear 2016 Steam 86% of 5,208 (Bloober, 15 Feb 2016). RE7 Steam 94% of 34,630 (23 Jan 2017). The Park Steam 71% of 1,722 (Funcom 27 Oct 2015).
25. Press Start 2019 Vol 4 Issue 1 "Silent Halls: P.T., Freud, and Psychological Horror" https://press-start.gla.ac.uk/press-start/article/view/121 : familiar + wrong = uncanny; changes must be small and slow so players doubt every detail; when nothing changed players still doubt; clock at 23:59 lets one moment repeat, midnight feels like a step into the unknown; doubt of own senses = powerlessness; first person removes distance.
- Allison Road (Lilith Ltd, UE4): 14-minute video 1 Jul 2015, Kickstarter goal GBP 250,000 stopped for Team17, cancelled 4 Jun 2016, resumed Aug 2016, no news since; weapons and objects to handle; five nights, clock ticks to 3:00. https://en.wikipedia.org/wiki/Allison_Road_(video_game)
- The Exit 8 (Wikipedia): UE5, one developer, 9 months; >3 million downloads; iOS 28 Mar 2025, Android 31 Mar 2025, Switch, PS, Xbox, VR; film 29 Aug 2025; "Exit 8-likes"; critics: short, little replay.
- OD (Kojima Productions / Xbox, UE5, upcoming; no date): "Knock" teaser Sept 2025 recalls P.T.; 1 Dec 2026 Kojima confirmed a mechanic that tones the horror down so easily scared players can go on. https://en.wikipedia.org/wiki/OD_(video_game)
26. Japanese Wikipedia https://ja.wikipedia.org/wiki/P.T._(ホラーゲーム) (read 2026-12-25): released in Japan 14 Aug 2014; concept test "how scary can Silent Hill be on FOX Engine" + test whether players want pure fear without fights; hid the name because "people see things with prejudice"; graphics and frame rate (held at 30 fps) kept down on purpose; last puzzle built so that normal game "common sense" does not work; held back visual violence; wanted "scary though nothing appears"; Silent Hills planned like a TV series, episode by episode, because AAA size breaks horror; final aim: feel family ties through fear; story first unlike Silent Hill and slowly becoming it.

---
# ADDED 2026-12-25, later session (after the second summary)

## More press / facts
- multiplayer.it preview, 16 Aug 2014 https://multiplayer.it/articoli/136201-silent-hills-dentro-la-nebbia.html : heard at the event (unconfirmed): graphics were held back so nobody recognises the Fox Engine; last puzzle was meant to hold a week; one player finished it live on Twitch within hours; guesses on first/third person and episodes.
- wololo.net, 10 Apr 2016 https://wololo.net/2016/04/10/how-to-redownload-p-t-silent-hills/ : fans found a trick to re-download it if they own the licence (do not describe how).
- Konami web Q&A, Apr 2015 (quoted in Quarter to Three thread): Reedus' picture gone "because our contract period with him has expired"; P.T. gone "because the distribution period has expired"; "P.T. was purely created to be a playable teaser".
- mp1st, 21 Oct 2026 https://mp1st.com/news/p-t-pc-port-developer-steps-back-after-called-fraud-death-threats : port's author steps back after 1.0.8 because of hate and threats; about 97% complete.
- PC Gamer interview Oct 2026: dataminer calls it "1:1 port of the entire codebase"; in work since 2024; author never owned a PS4.
- Kotaku 21 Dec 2019 (modder breaks out): each door leads to another map with its own ID; the end street is its own map, rendered live, larger than needed: hand-placed cars, plants, broken fences, rubbish; no collision (you fall through the floor); if you fall out Lisa kills you and it restarts. https://kotaku.com/modder-breaks-out-of-pt-and-explores-the-town-of-silent-1840577860
- ComicBook 21 Dec 2019: blood trail in the end scene leads to a pool of blood; potted plants on balconies. https://comicbook.com/gaming/news/pt-modder-silent-hill-map/
- SVG 23 Dec 2019: same, plus parking lots full of cars, overturned bins. https://www.svg.com/180587/the-untold-truth-of-p-t/
- Digital Trends (Sept 2019): game works with "switches" (state flags); headless body in the bloody bathtub behind the curtain never seen by players. https://www.digitaltrends.com/gaming/p-t-hacker-discovers-hidden-lisa-scene/
- Kotaku "Konami Sucks", 6 May 2015 https://kotaku.com/konami-sucks-1702695162 : "the puzzles are bad", "purposely obtuse"; "makes everything after that heartbreaking scare an exercise in frustration"; first 30 minutes up to the biggest scare "are close" to perfect; writer never finished it and does not care; likes to hand the pad to people who never heard of it.
- Polygon 5-6 May 2015 https://www.polygon.com/2015/5/5/8557807/pt-silent-hills-demo-pulled/ : distribution ended 29 Apr; still re-downloadable on 30 Apr; gone about 5-6 May; delete warning still promised a re-download; announced at Gamescom as "the world's first interactive teaser". Konami: "the embryonic Silent Hills project ... will not be continued". PS4s with P.T. on eBay for more than $1,500 (Polygon headline list).
- Kotaku 19 Sept 2014 theories https://kotaku.com/wow-people-are-still-coming-up-with-wild-silent-hills-1637043267 : husband may have been a photographer; aliens; "Jarith"; Swedish as wink to a streamer; "I'm having lots of fun exploring the ideas anyway".
- GameRant on RE Village House Beneviento https://gamerant.com/resident-evil-village-silent-hill-similarities-house-beneviento/ : weapons and items taken away, cramped, dark, baby creature = closest parallel to P.T.
- 404 / refused this time: polygon (2 guessed addresses), videogamer, gamerant hack page, dailydot, helpdeskgeek, stanforddaily, vice, kotaku review: 404; dsogaming refuses; wired and theguardian robots; bfi picture server robots; steam appreviews JSON gives the shop front page only.

## Pictures: candidates c050-c143 (looked at)
c050 first corridor lit 1280 (near c002) | c051 radio cabinet close, red light on radio | c052 look back from exit side: bathroom door, corner cabinet with lamp | c053 second leg toward the exit door | c054 start room with bare bulb | c055 cockroaches + door ajar | c056 Lisa slams/looks through bathroom door gap | c057 Lisa under foyer lantern, seen from corner | c058 "R3" picture frame on the floor | c059 cockroaches on foyer wall, exit door open onto start-like room | c060 foyer with exit door open | c061 foyer exit door ajar | c062 first corridor looking back to closed door | c063 closed exit door, bottles | c064 cockroaches on floor from bathroom door | c065 crushed cans | c066 photo frame partly filled in flashlight | c067 brightness screen with torn photo piece on the option screen | c068 photo piece in ceiling moulding | c069 photo piece on open stair steps | c070 teddy bear and pills by cabinet | c071 Lisa's face over shoulder, blurred | c072 completed portrait "My voice..." | c073 exit door, bottles | c074 foetus in sink with tap | c075 radio in flashlight, keys, ashtray | c076 flashlight on bathroom floor | c077 photo piece in plant pot | c078 bathroom mirror with Lisa reflection? | c079 paper bag in corner | c080 HELLO! by phone | c081 writing "I can hear them calling to me from" | c082 fridge bleeding red | c083 HELLO nearly gone, only "O!" left | c084 foyer after window broke, lamp on, writing on wall | c085 fridge swinging | c086 Lisa on balcony | c087 red crash screen "I'm heading there now" 7 languages | c088 radio cabinet in red | c089 clock 0:00 flashlight | c090 sink, green-blue light, last loop | c091 picture shifted in strips (glitch) | c092 toilet seen through peephole | c093 red hallway with peephole at right | c094 red maze blurred running | c095 phone off hook | c096 "No turning back now" + hole | c097 end street | c098 last loop dark corridor | c099 red eyes pictures and lamp | c100 gouged-out photo with hole | c101 Lisa full figure under lantern (1280) | c102 corridor, clock cabinet at right, window at end | c103 Reedus model (face, body, sculpt) from data | c104 Lisa sculpt + dress texture (1280) | c105 Lisa texture front/back (1600) | c106 fan joke DROP | c107 MGS V DROP
c108 port banner red corridor with Lisa + title (1672) | c109 Lisa leaning in the exit door, "from HELL" (1800) near c042 | c110 poster-like DROP | c111 option screen in the port (1920) | c112 port PC settings (1920) | c113 first corridor in the port with 124 fps meter | c114 foyer view back in the port 219 fps | c115 phone cabinet with lamp and photos (2000x1270) | c116 bathroom door from inside in flashlight (2000) | c117 end street empty (2000) | c118 end street with man (1920) | c119 first corridor bright (676) | c120 wide strip: paintings and corridor (2000x605) | c121 radio cabinet lit, view to corner (880) | c122 red foyer through flashlight cone (879) | c123 Lisa face jump scare close (1920) | c124 cabinet close: phone, portrait, pills, sweets (2560) | c125 Lisa mouth and teeth (1920) | c126 foetus in sink (2560) | c127 port graphics menu (2560) | c128 headless body in bathtub, unused (1400) | c129 red eye pictures cabinet (1400) | c130 phone with German line "glaubte ich ein Tele..." (1400) | c131 photo piece frame + clock 23:59 (1400) | c132 Lisa in first corridor, green light, by the hacked camera? (1400) | c133 radio cabinet half red in flashlight (1400) | c134 street + logo DROP | c135 Kojima photo DROP (event) | c136 paper bag leaking on table (trailer, 680) | c137 red corridor with painting (trailer 680) | c138 trailer card "Experience the world's first Interactive Teaser" | c139 dark figure through door (trailer) | c140 logo (680, double) | c141 flashlight circle on wall (680) | c142 toilet (trailer) | c143 "AVAILABLE NOW for Free on PlayStation Store!"

## PICTURES KEPT (92) - file names in images/ (step 4 done 2026-12-25)
001-pt-logo-brush.jpg
002-key-art-forest-stump.jpg
003-trailer-card-interactive-teaser.jpg
004-trailer-paper-bag-on-table.jpg
005-silent-hills-promo-flashlight.jpg
006-waking-up-floor-cockroaches.jpg
007-first-room-door-neon.jpg
008-start-room-talking-paper-bag.jpg
009-link-room-bare-bulb.jpg
010-first-corridor-first-look.jpg
011-first-corridor-exposure-lifted.jpg
012-corridor-end-gone-dark.jpg
013-corridor-look-back-closed-door.jpg
014-corridor-with-clock-cabinet.jpg
015-clock-23-59.jpg
016-clock-0-00-flashlight.jpg
017-phone-cabinet-lamp-photos.jpg
018-phone-cabinet-close-pc-port.jpg
019-phone-cabinet-in-flashlight.jpg
020-shadow-of-somebody-by-window.jpg
021-second-corridor-to-exit-door.jpg
022-second-corridor-look-back.jpg
023-paintings-and-first-corridor-wide.jpg
024-radio-cabinet-warm-lamp.jpg
025-foyer-lantern-exit-open.jpg
026-radio-cabinet-wedding-photo.jpg
027-radio-in-flashlight.jpg
028-radio-cabinet-half-red.jpg
029-lantern-red-high-foyer.jpg
030-exit-door-closed.jpg
031-foyer-coat-stand-cockroaches.jpg
032-teddy-bear-and-pills.jpg
033-r3-hint-written-on-photo.jpg
034-bathroom-door-ajar-flashlight.jpg
035-flashlight-on-bathroom-floor.jpg
036-locked-in-bathroom-door.jpg
037-dirty-mirror-over-sink.jpg
038-bathtub-dark-water.jpg
039-sink-foetus.jpg
040-sink-cold-light-later-loop.jpg
041-unused-body-in-bathtub.jpg
042-gouge-it-out-photo.jpg
043-gouged-out-photo.jpg
044-fallen-window-frame.jpg
045-foyer-after-window-broke.jpg
046-wall-writing-unfinished.jpg
047-hanging-fridge-bleeding.jpg
048-blood-puddle-under-fridge.jpg
049-red-foyer-beyond-dark-corridor.jpg
050-red-foyer-exit-open.jpg
051-hello-on-the-wall.jpg
052-hello-only-o-left.jpg
053-red-light-round-the-corner.jpg
054-eyes-moving-in-frames.jpg
055-eyes-mirrored-alcove.jpg
056-red-maze-hole-in-wall.jpg
057-red-maze-running-blur.jpg
058-no-turning-back-now.jpg
059-peephole-view.jpg
060-foyer-look-back-lit-corner.jpg
061-picture-tears-in-strips.jpg
062-picture-slip-first-sign.jpg
063-fake-crash-grey-upside-down.jpg
064-fake-crash-red-heading-there-now.jpg
065-last-loop-green-flashlight.jpg
066-forgive-me-lisa-writing.jpg
067-torn-photo-frame-and-clock.jpg
068-completed-portrait-with-text.jpg
069-six-photo-piece-places.jpg
070-stairs-behind-exit-door.jpg
071-brightness-screen-photo-piece.jpg
072-phone-with-flashing-verse.jpg
073-lisa-under-the-lantern.jpg
074-lisa-full-figure-foyer.jpg
075-lisa-silhouette-red-beam.jpg
076-lisa-outside-the-window.jpg
077-lisa-on-the-balcony.jpg
078-lisa-in-the-bathroom.jpg
079-lisa-leaning-in-exit-door.jpg
080-lisa-in-red-corridor.jpg
081-lisa-face-attack.jpg
082-lisa-mouth-close.jpg
083-lisa-model-and-dress-texture.jpg
084-lisa-texture-front-back.jpg
085-player-model-from-data.jpg
086-ending-face-reveal.jpg
087-ending-empty-street.jpg
088-ending-man-walks-away.jpg
089-options-screen-pc-port.jpg
090-graphics-menu-pc-port.jpg
091-pc-settings-pc-port.jpg
092-foyer-look-back-pc-port.jpg

## Similar games: player reviews read on Steam community (names left out)
- Visage positive page (6 read) + negative page (10 read) = 16. https://steamcommunity.com/app/594330/reviews/ and /negativereviews/
  + "some of the best" atmosphere and sound; have to take breaks; "expected a crappy PT copycat" but found a true horror experience; pause menu only after 4 s countdown so you cannot skip a scare (funny + clever).
  - no direction: "Any and all atmosphere in this game gets smothered by the frustration of having to scan the house up and down"; "Half the time im to frustrated to actually be scared"; sanity meter + lighters + pills "replaced all feelings of fear with frustration", wish for a short story walk without them; inventory "fights against the player"; needs a guide; "spiritual successor to P.T., ... simply too frustrating to enjoy" (3 h, stopped).
- Steam community asked for pause until 02:36 -> later: MADiSON 1670870, Exit 8 2653790, Layers of Fear 391720, The Park.

## Port's test routes (tests/walkthrough/*.txt, read 2026-12-25) = real positions and triggers in metres (facts only)
- Order proven by the FULL route: start, f010 walk, f005 TASK, f020 walk, f030 TASK, f040 walk, f060 TASK, f050a walk, f050b TASK, f070 walk, f080 walk, f090 TASK, f100 walk, f110 maze A/B/C TASK, f120 wait, start room, f160 TASK, ending. => rhythm: free loop / task loop alternating.
- Place: first leg from about z=-6 to corner z=7.5 (first waypoint -4 to corner = 11.5 m; whole leg guess 14 m); second leg x=0 to -11 = 11 m; bathroom door 2.4-3.2 m after the corner on the right; radio cabinet about 8 m after the corner; stairs x=-11 to -14.2 (1.0 m down), link-room door at -17.5 (1.4 m lower than the corridor). One loop = about 32 m walk; 15 loops go about 21 m down (computed).
- f005: walk to the locked exit door (7.7 m), on the way back at 6.1 m the bathroom rattles; go back about 5 m into the first leg -> exit door open.
- f030: at 4.4 m the exit door slams; go near it (10.2 m) -> bathroom door opens a crack; face the gap within 15 degrees and zoom -> Lisa slams -> exit door opens.
- f060: at the corner the lights change + bathroom wide open; take flashlight (look) -> door shuts; look at baby in sink -> steps, rattling; look at mirror -> door opens a crack; push toward it -> free.
- f050b: stand at the radio cabinet, look at photo, press X.
- f090: look at HELLO, look away 4 times, then look at the writing in the foyer.
- maze A: legs 13.6 / 9.8 / 12.3 / 19.4 m; maze B with the hole; maze C = normal corridor to the exit.
- f160: walk 4.5 m -> clock scene; 10 steps; "jack"; wait; phone at the corner.
Files written so far: 00-overview.md (done).

## STATE NOTE of the second teammate (2026-12-25, about 08:50 EST)
- Read everything (all 11 files, port source, guides). Files 10 and 12 still missing; corrections per file listed below are to be made.
- 00: port went on after 1.0.8 (GitHub page names releases up to and including 1.1.1 = MIT, later ones GPL-3.0); issue list closed because of spam attacks, bugs go to Discord (README).
- 01: first start = forest picture, invented logo, options once, then the voice (Den of Geek, port page); flashed scraps in five languages (IT, DE, PT, JA, EN); Spanish, French and some English lines whispered or backwards; follower that kills = loop 8, in 11 and 15 only after a rush; rush ends at 0.8 m = she jumps 3 m behind you; solving any riddle switches Lisa off for the rest of that loop; baby cries in 4, 6, 9, 10, 11; crying in loop 3 = Lisa; bag talks only after Lisa has caught you.
- 02: 33 cutscenes (not 40). 06: music table only from port labels: start room ambience; hallway ambience; hallway music loops 4 to 6 (unrest03); before Lisa appears (herald); loop 10 (unrest02); red maze (f110); ending; 3 unused.
- 08/09: recount Metacritic from the saved page (56 shown, 2 hidden as spoilers).
- Sister folders hold Steam reviews that speak of P.T. (043: 192, 044: 32, 035: 6, 036: 4 ...) = extra open source of player views on P.T.
- Searches used so far: 0 of 6.

## STATE NOTE of the third teammate (2026-12-25)
- All 13 files, 92 pictures and images/index.md are there; 10 was checked, 12 written by me. "check 038" passes; "quotes 038" shows one line (07 options text, verified on pictures 071/089, keep).
- Fixed: P.T. mentions in sister Steam reviews recounted from full raw.jsonl texts (222/1,996 Visage, 41/1,464 MADiSON); press attribution on influence; cockroaches "end to end"; paying posts (two, not five); TGS film; opening door (port); art claims.
- All 92 pictures seen on small overview sheets (since deleted), details checked on light copies.
- Advisor consulted before handing in (one answered call); its fixes are applied; check complete, quotes clean but for the verified 07 line. Manual finished.
- Prices corrected after the advisor: US list prices from store.steampowered.com/api/appdetails?cc=us&filters=price_overview (read 2026-12-25): MADiSON 34.99 (not 17.99), The Exit 8 3.99 (not 2.49), Layers of Fear 19.99, Resident Evil 7 19.99, Luto 19.99, Infliction 19.99, The Park 12.99, Visage 34.99; POOLS 9.79 (manual 048). The older lines above with other prices are regional and wrong.

## Problems and blockers
- **State at the end (2027-01-02): done.** Check 1: 11 gaps, check 2: 11 gaps, check 3: 1 gap, all mended; check 4 (short, only the changed passages): PASS, 5 small rows put in. Checks and repairs worked from the saved pages, because no website opens from this computer. Small things of checks/038-2.md (the sign that recalls the Halo of the Sun, the options screen like Ground Zeroes, Lisa seen behind you in the bathroom mirror, 'he' for players whose gender nobody knows) are not all in.
