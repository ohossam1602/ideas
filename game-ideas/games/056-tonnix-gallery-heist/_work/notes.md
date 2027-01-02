# Notes 056 Tonnix Gallery Heist (= Tontics: Gallery Heist, Steam 5644030)

## STATUS LOG (newest at the bottom)
- 2026-12-25: started. Brief, instructions.md 4/5/7 and tools/gm.py read. Collector still running (reviews, news, pictures).

## FACTS (with source)
- Full title Tontics: Gallery Heist; developer + publisher Petrikor Studios (Steam store page, 2026-12-25)
- Legal: (c) 2026 Petrikor Film Medya Yapimcilik Sanayi ve Ticaret Limited Sirketi (Turkish film/media company) (Steam store page)
- Engine: Built with Godot Engine (MIT) (Steam store page legal line)
- Music + sound effects licensed from Envato Elements, extra sound effects made with Krotos Studio (Steam store page legal line)
- AI disclosure: paintings + photographs in the gallery and the two end-of-round cinematics made with help of AI tools, then selected and edited by team; translations with AI assistant, reviewed by team; no AI used while playing (Steam store page)
- Released 16 Dec 2026, Windows only. US price 6.99 USD, -25% = 5.24 until intro offer ends (store interface cc=us). Page from this PC's region: 4.99 / 3.74 USD.
- Reviews 2026-12-25: Mixed, 45% of 170 (77 pos / 93 neg). Players in game 2026-12-25 00:28 PC time: 566 (steamcommunity app hub)
- Up to 8 players, 12 languages (interface only, no full audio). 43 achievements.
- Content: slapstick, no blood; guards carry thieves over shoulder; thieves can shove guards; fart sounds; unmoderated voice chat.
- Review history: from 2026-12-16: 65 pos / 89 neg; from 2026-12-23: 12 pos / 4 neg  -> mood improving in last days (find out why in news)
- Min spec: i5-8400 / Ryzen 5 2600, 16 GB RAM, GTX 1060 / RX 580, OpenGL 3.3, 4 GB disk. Rec: RTX 2060 / RX 5600 XT.
- Tags: Casual Heist Stealth Party Game Espionage Action Online Co-Op Multiplayer PvP Co-op Time Management Team-Based Detective Indie AI Investigation Funny Third Person Stylized Cute
- 3rd-party EULA. Links on store: Instagram TikTok YouTube. 6 curators.

## TO DO
- links on store page, news, achievements, reviews, pictures, web search (press, reddit, tiktok, devs), similar games

## STATUS 00:40 - steamcommunity.com PAUSED us until 01:34 (429). Do not try it before then. Threads still to read afterwards:
358762988943993177 563676416987693760 563676416987695146 358762728126679709 358762728126654420 563676416987704315 358762728126508170 563676416987710043 358762728126592901 358762728126460513 358762728126460859 358762728126468821 563676416987686240 563676416987702732 563676416987701258 563676416987686160 563676416987700177 563676416987697746 563676416987686998 563676416987686636 563676416987683539 568179925765367748  (address: https://steamcommunity.com/app/5644030/discussions/0/ID/) + 2 in Events & Announcements (https://steamcommunity.com/app/5644030/eventcomments/)

## FACTS FROM EULA (https://store.steampowered.com/eula/5644030_eula_0, last updated 22 Dec 2026)
- Intended for age 13+. Photosensitive warning shown at EVERY start; "red alarm lights during a chaos event and the dance floor" flash.
- Join a room with ROOM CODE or Steam invitation. No servers: room hosted on one player's PC (host), others via Steam network. Host can remove players.
- Mic is ON when entering a room. V = toggle mic (default). Each player's voice can be lowered/muted in settings. Voice rules: team, distance, radio.
- Drawings shown to other players in round only, not kept.
- net_log.txt connection log on the PC. Separate profile file per Steam account.
- Profile keeps list of up to 20 recent players, last lobby for REJOIN, total XP -> level and BADGE; level is shared with others in lobby.
- Streaming/monetised videos allowed. Governed by law of Turkiye. Contact = Steam discussions.

## THREADS READ (19 of 41) (steamcommunity discussions, 15-24 Dec 2026)
- 16 Dec dev: PUBLIC LOBBIES ARE NOW LIVE ("can we play with people we don't know?" was one of the first requests). Reply: freezes up to 5 min, music starts to play worse.
- Discord server discord.gg/tontics with looking-for-group section (one user 22 Dec: "invite is invalid")
- BUG 24 Dec: guard can lock a caught thief inside the SURVEILLANCE/SECURITY ROOM instead of jail -> soft-lock, door locked from outside.
- Mic problems: 3 threads (mic stops; fix = disable other mics in Windows, default device, game audio settings has button "Steam microphone settings").
- GeForce Now: not at launch; dev noted request.
- Suggestion: security should be able to call LOCKDOWN of all doors ~45 s after spotting a fake, "when you spot a fake painting hung up it's already late".
- Music can be turned off only in menu, not during play (23 Dec).
- Bugs 22 Dec: guards won on time but end screen said robbers won; a guard held on to THE KNIFE without picking it up; items can be PICKPOCKETED from guard or SHOULDER-CHARGED off them.
- "cara estao usando as SAIDAS para fugir" thieves use the EXITS (of level) to flee, too easy.
- Crash/freeze: one player frozen for all, reconnect fixes but only comes back as ghost.
- "New update is bad" 22 Dec: security no longer has to throw robbers into the cage -> robbers can no longer time their breaks; wants a Hide and Seek mode; "incredibly fun game".
- no invert-Y option. "gets boring so fast, very hard to get out of the cell". "should be called Lost connection to host" (10 games started). Lag 15-25 fps on RX 6600.
- AI No Buy thread: argument over AI art ("Won't throw my money at slop") vs "gameplay loop is honestly fun, a good starting point".

## SOURCE A: tontics.org (independent guide site, read 2026-12-25; labels each fact by source; pages dated 17-21 Dec 2026, so before the 22 Dec patch) - all pages saved in _work/pages/
- 43 achievements full table with % (17 Dec 2026): page tontics.org/achievements/ (22 thief, 21 security, 0 hidden)
- 160 paintings and photographs (developer reply on Steam, AI thread)
- Five steps (dev Short "How to steal a painting in 5 steps", 16 Dec): photo -> hide + paint -> cut -> tape fake -> roll to van
- 3 arrests per round (dev Short "Meet Rocco" 15 Dec; HUD "Arrests left: 3"); 3 wrong = fired ("Unemployed Security")
- HUD: team portraits top left (cell icon = locked up), round timer top centre, sticky-note digits top right, item slots bottom centre, CHARGE badge bottom right, "Arrests left" for guards; screenshots show timers 44:45 and 24:32
- Painting UI: reference photo with "Change", palette blobs left, brushes THIN/NORMAL/THICK/ERASER, undo/redo/CLEAR ALL, LIKENESS % bar with divider, Cancel/Finish. Screenshots: likeness 35, 43, 43, 61%.
- Tools: Camera, Paint Supplies, Utility Knife, Tape, Canvas Roll; access: Brass Key, Keypad sticky notes (3 digits, no slot), Guard Keycard (pickpocket)
- Keys: WASD, mouse, LMB shoot/paint/cut, wheel frame, 1-3 slots, X drop, T or middle mouse CHARGE (~28 s cooldown) (wiki only), E drop / hold F throw prisoner (screenshot), E examine painting, V mic (EULA)
- NPC visitor models per wiki: Tony, Rosie, Gus, Nora, Bert (cosmetic). Guard character: Rocco (dev Short).
- Cell minigames: block stacking (wiki), slide puzzle (store screenshot). Teammate can free from outside with access card ("Locked - access card needed").
- Ghost: after drop-out; only own team sees/hears (dev Short "Why is he a ghost?" 12 Dec). Cannot pick up tools.
- Host rules: number of guards, number of paintings, round clock, forgery similarity, teammate outlines toggle (wiki)
- Presets by fan wiki: 2-3 players 1 guard 1-2 paintings; 4-5: 1-2 guards 2-3 paintings; 6-8: 2-3 guards 3+
- Timeline: 9 Dec countdown Short; 11-15 Dec daily Shorts (NPC disguise, ghost, Meet Rocco, hide-and-seek teasers); 14 Dec gameplay trailer 1:12; 16 Dec launch + public lobbies same day; discount ends 26 Dec 18:00 UTC
- Review snapshots: 17 Dec 36 reviews 38%; 18 Dec 64 reviews 42%; 20 Dec 116 reviews 39% (Mostly Negative); 25 Dec 170 reviews 45% (Mixed)
- Known reports: 60 FPS cap; Win11 error 0x11C7; paint on floor can't be picked up after cutting; jail drop difficulty; cut sensitivity; item visibility
- Player numbers steamranker.com 24 Dec 2026: 565 now, 24h peak 855, all-time peak 925 on 20 Dec 2026; 198 ratings 48% positive (all purchase types?) ; Twitch peak 40,233 viewers, 7-day avg 7,760
- 22 Dec patch (search result, to be checked in news.md): Easy mode for cutting, shorter tutorial, better performance, player levels, shorter sliding puzzle + memory minigames

## SOURCE B: tonticsgalleryheist.wiki (independent fan wiki, launch build 16 Dec 2026, some pages 22 Dec; reads partly as tactics inferred from screenshots -> label "fan wiki"). All pages saved in _work/pages/
- Menu path: main menu ONLINE CO-OP -> PUBLIC LOBBIES (Steam announcement 19 Dec "Big Update Coming Soon")
- Before spawning, thief picks visitor look (Tony, Rosie, Gus, Nora, Bert). [CHECK vs. reviews: can you choose?]
- Places named by wiki: main atrium, colourful ground-floor wings, upstairs Renaissance wing, Director Room, security offices/storage, bathrooms with stalls, dungeon cell, side offices, central staircase
- Knife: trace red outline inside frame until green. Banner "FORGERY HUNG" blue blueprint.
- Portrait frame states: green active, bars = jailed, cyan SPECTATOR ghost
- Stacking game: "click the button to stack below"; mis-stack resets
- CHARGE [T]/middle mouse ~28 s
- Preview of patch (19 Dec): cutting improvements, performance, shorter fixed tutorial, see who carries items, arrest improvements
- Wiki strategies: 4 crew roles; four-pass painting (thick base 5-8 s, mass 8-10 s, contrast normal 6-8 s, thin 4-6 s) - unproven numbers = wiki claim
- "Doorway breakout sprint": bolt when the guard opens the cell for 2nd prisoner (matches thread complaining 22 Dec patch removed that)

## WHAT THE 18 STORE PICTURES SHOW (opened one by one at full size) c001-c018
- c001 Renaissance hall: dark green walls, gold frames, plump parodies (Mona Lisa, Arnolfini couple with dog, Girl reading, Bacchus with grapes, cardinal, man in red turban), white marble David-like chubby statue on pedestal, bronze Thinker, patterned parquet floor, black benches. Third-person camera behind player. Timer 44:45. 2 numbered slots. CHARGE badge with middle/right?-mouse icon (yellow = mouse wheel/right part).
- c002 atrium: white stone floor, yellow wall, arch into turquoise/rainbow colour room, glass+wood open staircase, tall purple marbled statue of 3 stacked acrobats, sign RENAISSANCE upstairs over dark red arch, green/yellow deco carpet, turquoise+red benches. Timer 55:08. 3 slots, prompt [T] under CHARGE (older build), red MICROPHONE OFF bottom left.
- c003 camera view: first-person, darkened surround, bright square frame with white corner marks, [LEFT CLICK] SHOOT [WHEEL] FRAME [WALK] LOWER, notes DIGIT 1 = 5, DIGIT 2 = 8; slots: 1 camera, 2 rolled canvas, separate key slot without number; teammate MELISA as small cyan outline through wall; frames with bars + red word YAKALANDI (Turkish for caught, left untranslated). Timer 25:56
- c004-c007 painting screen: white stone floor as table, tubes + caps, 20 paint blobs (4x5) whose colours are taken from the painting (all-brown palette for the brown picture), polaroid REFERENCE PHOTO - CHANGE, BRUSH: THIN/NORMAL/THICK/ERASER as hand icons (1,1,2,4 fingers), undo, redo, blue CLEAR ALL, torn-edge canvas, giant finger as cursor, LIKENESS %NN bar with pass line, CANCEL (grey), FINISH (green).
  PASS LINE MEASURED in pixels: c004 = 22.0% , c006 = 22.0%, c005 = 42.9%, c007 bar ends exactly at the line at 43%. => at least two settings of forgery accuracy: 22% and 43%.
- c008 cutting: first-person hand with yellow knife, red band along the frame turns green, blade follows; wobbly line; timer 14:50; Moon = SPECTATOR (cyan, eye badge)
- c009 blueprint pop-up "PAINTING 3 - FORGERY HUNG" with white line drawing; forged picture hangs with brown tape at edges; canvas roll on floor at feet; ghost = translucent ice-blue body; CHARGE on cooldown 28 S; name tag over teammate
- c010 reception: lilac walls, grey reception desk, SECURITY door sign, guard, big surreal painting (eyes, clock eye, tree), linocut black-white pictures, man carrying tea glasses in striped suit; a guard far away carries MOON; cooldown 33 S
- c011 guard view: ARRESTS LEFT: 3; 3 handcuffs as slots; second guard throws a thief up; man (suspenders) touches/cuts Mona Lisa; School of Athens parody
- c012 thief looks at a taped fake; [E] EXAMINE THE PAINTING, [X] DROP; 7 slots (roll, tape, camera, paints, knife, empty, key) -> older/test build; DIGIT 1-3 = 7 3 9; roll on the floor
- c013 dark storeroom with shelves: eyes glow white like lamps, small round cone of light; player paints squatting on a shelf; timer 26:11
- c014 security room: strong blue + lime walls, light-blue floor, desk, laptop, filing cabinets, cell with waist-high bars at the end, screen with red alarm lamp above it; [F] DROP - [F] HOLD: THROW; thief on shoulder
- c015 photo hall: white walls, black frames, photos, pink balloon-like figure, golden stacked figure, white head on column, black benches; thieves cut + paint in the open; Nora-like green-haired woman with belly tattoo; 47:43
- c016 inside the cell: waist/chest-high bars, LOCKED - ACCESS CARD NEEDED, 3 thieves CAUGHT, guard brings 4th; Mooncake (brown sweater) crouches beside the desk to rescue
- c017 slide puzzle in cell: CLICK THE PIECES TO SLIDE THEM AND COMPLETE THE PICTURE, 4x4 with one gap, Mona Lisa, small finished picture at right, ESC EXIT; timer 39:35
- c018 result: WINNERS, 2 guards dancing (handstand + sway), buttons STATISTICS / MAIN MENU / NEW ROUND, plain blue background
- Visitor looks seen: (1) man grey shirt red tie navy trousers brown hair [Tony? icon 1], (2) older man white shirt suspenders green trousers comb-over [Gus?], (3) bald man green striped T-shirt [Bert?], (4) woman green bob, black crop top with purple heart, belly tattoo [Nora?], (5) woman brown bob, rust-brown sweater, beige trousers, (6) woman blond bun, pink flower top, light-blue trousers [Rosie?]  -> at least 6 looks. Guard: navy uniform, cap, yellow vest SECURITY, headset, dark eyes.
- Player frames glow green when (guess) that player talks. Caught = bars + red CAUGHT. Spectator = eye badge + cyan word.
- Timers up to 58:01, so host clock of 60 minutes was used for the store pictures.

## MORE SOURCES (read 2026-12-25 ~00:50)
- markan.games (24 Dec 2026): est. 5,177 / 11,503 / 27,493 copies sold (estimate); est. net revenue 14k/32k/76k USD; followers 319 at launch -> 757; install size measured 553 MB; Steam Cloud: no; last update 22 Dec 2026; #489 US top sellers; daily peak players: 18 Dec 648, 19 Dec 647, 20 Dec 887, 21 Dec 750, 22 Dec 750, 23 Dec 920; lowest per day 118-173. Twitch 23 Dec peak 661, avg 135. Similar by tags: Eggstraction, West Hunt (1570330), Deceive Inc. (820520), Airport Security Sucks! (4285690), Pigeon Agents (5538620), Moo Who? (4948000), Drunk Builder Simulator (3113750), Hide and Moo!, (2355860?)
- tontics.wiki (built from store page + EULA + screenshots): EU price 6.79 EUR -> 5.09; age ratings Germany 12, Brazil 14; same rules
- guideworlds.com guide (16 Dec, built from store + achievements): routes; "upstairs door can let you escape at cost of dropped items"
- tonticsgalleryheist.shop: UNRELIABLE filler (invents "ranked match", "paint fully dry", "big egg") -> NOT USED
- Refused/unavailable: reddit r/tontics (robots), steamdb (refuses), goood.games (robots 503), steamplayerstats.com (robots 429), Twitch category (needs JavaScript)

## SIMILAR GAMES (own Steam pages, read 2026-12-25; prices as shown from this PC's region)
- West Hunt (NewGen / Wandering Wizard, 23 Mar 2023, EA 14 Jun 2022): 84% of 1,530, Very Positive. 1-10 players, Old West, outlaws blend with townsfolk doing missions (bribe barman, poison water, steal from bank, pray), sheriffs shoot; shoot an innocent and you lose; mailbox hints; notoriety lowered by side missions; bots fill empty seats; Prop Hunt mode; 5 maps + 3 prop maps; random look/missions/mailboxes each match; crossplay; 12 languages; 4 GB RAM min
- Deceive Inc. (Sweet Bandits / Tripwire Presents, 21 Mar 2023): 84% of 3,728 English; disguise as anyone, gadgets, extraction shooter; PC Gamer quote "creative blend of sneaking and shooting"; player bot lobbies added for new players
- Airport Security Sucks! (JakeHub, Metater / Jatater, 5 Jun 2026): 85% of 605; smugglers blend in with NPC travellers vs TSA; VOICE COMMANDS control crowd, dog, parrot; 4 maps, many modes, cosmetics, lobbies as big as PC allows, public lobbies; "Hijacked" mode; 2 GB RAM min
- Pigeon Agents (Mr Anderson / G4H, 11 Dec 2026): FREE, 94% of 474; find the other player-pigeons among pigeons before they find you
- Moo Who? (SAT Productions, 21 Aug 2026): 68% of 228 all, 87% recent; animals must make sounds into mic; flies reveal the silent; 2-8 players
- Eggstraction (TwoShoedGames, 10 May 2024): 86% of 101; 4v1 chickens steal eggs from farmer; "not designed for solo or bots"
- Perfect Heist 2 (Steam 1521580): 94% positive ~2,741 reviews; bank, robbers hide in customer crowd, knock out employee for clothes, drill/bomb/hack; 32 classes; cops cameras, check IDs, thermal vision [read own page next]
- Perfect Heist 2 (yeswecamp, 10 Dec 2021, own page): 94% of 2,519 English; bank; robbers blend in customer crowd; 32 classes, 20+ weapons; level editor + Workshop; 5 maps + custom; single-player option; first-person focus "due to third-person allowing to look around walls", 3rd person as server setting; Windows + Linux; 4 GB RAM
- SpyParty (Chris Hecker, John Cimino, EA since 12 Apr 2018): 77% of 1,148; 1 v 1: spy at cocktail party among AI guests with missions, sniper with ONE bullet; games ~3 minutes, 10-20 per match; spectate + replay system; new tutorial
- Haunted Heist (autotroph games, 12 Oct 2026): 95% of 174; 3-8 players; Heisters find gems in procedurally generated mansion, Tricksters with abilities (disguise, voice swap, mute, invisibility); not for ours: demons/magic? (haunted mansion only)
- Hide and Moo! (Black Sea Studios, 25 Aug 2026): 75% of 53; record own animal sound, then match it; hunters guns; 2-8; public/private lobbies; configurable rounds
- Among Us (Wikipedia, read 2026-12-25): 4-15 players, up to 3 impostors, 5 maps, host options (speed, meetings, tasks), emergency meetings/votes, mobile + PC, cosmetics
- Search for another game with hand-painted forgery + crowd hiding: none found (WebSearch 2026-12-25)

## OFFICIAL NEWS (2 posts; full text from store events data, page saved as store-...ajaxgetpartnereventspageable...txt; public address https://store.steampowered.com/news/app/5644030/view/617719704881989633 and .../617719704881988306)
### 19 Dec 2026 "Big Update Coming Soon" (52 up / 2 down): ONLINE CO-OP -> PUBLIC LOBBIES; announces cutting, performance, tutorial, carrying, arrests
### 22 Dec 2026 "Big Update Now Live!" (21 up / 0 down) - all players in a lobby need it
- CUTTING: Easy (default): four edges one at a time, hold yellow arrow and drag to the ring, small sideways moves don't interrupt, releasing early resets only that edge. Hard: trace the strip round the whole painting in one pass as before, strip now wider. Fixed line breaking at corners. Host switches in Round Settings.
- TUTORIAL rebuilt: much shorter, own small gallery, play both sides (steal first painting as thief, then first arrest as security). New players must complete it once before online co-op.
- PERFORMANCE: less CPU/GPU load in crowded rooms; graphics prepared on loading screen (first load longer); visitors + players move more smoothly (before: security could identify players by the choppy walk of the visitors around them); Performance preset; FPS limit 30/60/90/120; VSync; hosts warned if PC or connection may struggle.
- ITEM INFO: icons under teammates' portraits show who carries each tool, keycard, roll; TASK MENU (T) shows who has each item and which room it is in; host can turn off Item Info in Round Settings; location of rolls stays visible.
- ARRESTS: carry suspect to YELLOW RING in the security room, press E; works with cell door open or closed. Arrest achievements unlock only after the VERDICT.
- CELL PUZZLES: teammate taking over continues where you left off; reset only when chaos begins; sliding puzzle 9 pieces instead of 16; MEMORY GAME 30 pairs instead of 42. Fixed ways to pass through/reach past bars and closed doors. A roll thrown into the cell is returned outside.
- LEVELS: 100 levels, 10 badges (new badge every 10 levels); XP at end of each round by contribution, both sides; more deliveries = more XP; wrong arrests reduce XP; no contribution = no XP even if team wins. Level shown in main menu, team's levels in lobby.
- LOBBIES: name your lobby; search by lobby or host name; labels in lobby / viewing results; Back to Lobby (host changes settings after round); Rejoin Last Lobby; Recent Players (last 20, links to Steam profile); hold SPACE to skip final video.
- SETTINGS: mouse sensitivity; separate sliders for game music and sound effects, both with MINIMUM 20% "to keep proximity voice chat fair"; audio settings in pause menu; graphics own page.
- FIXES: jumping into the van with the roll counts as delivery; once one thief enters the code, teammates needn't; code notes appear in position of their digit; TOILET CABIN doors can be opened while carrying someone; updated van + inventory box, new sky outside gallery; visitors sitting/using toilets fixed; round continuing after one security left and the other ran out of arrest chances fixed.
- 10 pictures in the post (Steam clan images /46784772/HASH) -> add as candidates
## REVIEW TOTALS (Valve interface, 2026-12-25): 93 positive, 102 negative = 195, 48% positive (all languages + purchase types); store page shows 170 (Steam buyers): 45%. Negative median 0.5 h, 28 refunded; positive median 3.0 h.

## REVIEWS: NEGATIVE PORTION 1 of 1 - READ COMPLETELY (99 texts, N1-N99; one text twice)
Counts by me (a review can count in several):
- Tutorial forced / long / broken: 34 (N5 12 13 19 22 26 27 28 29 31 37 38 39 42 45 48 50 51 54 56 60 62 66 68 69 70 71 73 79 81 85 87 89 90). Lengths named: 15-30 min (N28), 30 min (N29), 20 min (N45 "20 minutes tutorial, 2 minutes in game, refund"). Restarted 4 times (N19), 3 times (N37).
- "AI slop", vibe-coded, AI look: 33 (N4 5 10 25 28 30 31 35 36 38 43 45 47 49 50 54 58 60 61 64 66 71 74 77 78 80 84 90 92 93 94 96 99). AI pictures on the walls: N38, N99; AI cutscenes/music: N99
- Cutting the painting: 23 (N10 12 13 21 22 26 27 29 33 34 40 41 51 53 54 62 64 66 68 70 76 81 86) "like Operation but on hard mode" N51; "one tiny deviation starts the whole thing over" N81
- Performance, lag, freezes: 15 (N26 28 31 44 54 58 60 65 68 72 79 84 93 96 98) + crashes N64 N69
- No public lobbies at launch / needs friends: 10 texts (11 reviews) N1(x2) 2 3 7 8 10 11 14 16 18; needs 4-5 friends N63; huge group N82 N90; lobbies empty later N68 N99
- Bugs: ~19 (N15 19 23 34 37 39 50 60 69 74 75 77 79 83 85 86 87 89 90). Concrete: painting drops out of map/can't pick up in tutorial (N39 N85 N87); falling through floor (N79); past keycard door by bug, trapped (N87); jump in corner of jail to get out (N83, 13.5 h); locking NPCs in security office (N15); can't grab canvas (N75); no inventory box in some rounds so loot lost for good (N86); NPCs walking into one picture (N86)
- Thieves too weak: 5 (N34 52 76 82 86). Guards too weak with 1 guard vs 2+ thieves: N9
- Boring/not fun: ~7 (N6 20 32 59 88 95 97)
- Achievement popup gave away a right arrest: N28 N31 (fixed 22 Dec)
- Music too loud / can't be turned off: N34 N67 N93 (N24 ears) ; "so loud that you cannot hear your teammates" N67
- Losing all items when caught: N76 N86. Hard to find items/painting, no map: N68 N76 N86 N99
- Prison mini-games too long/horrible: N34 N64. Microphone trouble N34. No return to lobby between rounds N34 (fixed 22 Dec)
- No controller N82; Steam Deck touch screen used for cutting N66
- Gap between ledge and van, fell, start again: N68; void outside door in tutorial N87
- Praise inside negatives: concept/idea good in ~16 (N5 10 14 16 22 34 50 60 68 70 86 90 93 94 95 +N52 "fun game"); voice changer "absolute comedy gold" N93 (German)
- Asked for: public servers, bots, outfits common to legendary, currency/reward N10; own cuts without a track N81; multiple cuts N51
- Comparison: "Just play Perfect Heist 2 or something" N64
Quotes: N34 (thieves must collect tools, all stages; guards one thing), N51, N81, N12 "I deleted this game based off of the cutting mechanic alone", N45, N67

## REVIEWS: POSITIVE PORTION 1 of 1 - READ COMPLETELY (83 texts, P1-P83; 10 more only a word). TOTAL READ: 182 texts (99 negative + 83 positive); 194 rows in raw.jsonl
By day pos/neg: 16 Dec 11/17, 17 Dec 24/18, 18 Dec 6/10, 19 Dec 8/19, 20 Dec 14/16, 21 Dec 5/6, 22 Dec 12/9, 23 Dec 5/3, 24 Dec 8/3. => 16-21 Dec 68/86 = 44% positive; 22 Dec 12/9 = 57%; 23-24 Dec 13/6 = 68% (patch 22 Dec 21:24 UTC). Hours when writing: positive median 3.2, negative median 0.5; 74 of 101 negatives under 1 h, 41 under half an hour; 25 positives after 5+ h, only 2 negatives after 5+ h.
Counts by me (positives):
- Best in a group / with friends: 39 (P3 5 7 8 9 11 13 15 17 18 20 26 28 30 31 32 34 35 36 37 38 42 44 45 48 50 55 56 59 60 62 66 69 70 73 74 76 80 82). Size named: 4 (P8 P66), 5+ (P34 P38), 3-5 (P55), max 5 (P56)
- Laughing / funny / hilarious: 29 (P1 3 5 9 11 12 13 14 19 21 24 35 38 40 41 42 43 45 48 50 51 55 58 59 62 69 79 81 82)
- Works with strangers since public lobbies: 9 (P2 15 19 27 32 41 51 56 78)
- Idea of hiding among visitors / core concept: 12 (P6 7 10 11 13 22 25 46 56 60 68 73) + ~16 negatives praise the idea
- Developers answer fast: ~10 (P2 12 15 22 27 33 62 69 72 76)
- Voice near you + changed pitch: P11 P13 P16 (+N93 "absolute comedy gold")
- Look, chubby figures: P7 P9 P10("clay figures") P45 P63 (+N70)
- Easy to learn: P18 45 66 78 (P12 "simple but hard", P21 small learning curve, P54 "after 2-5 games")
- Price fits: P17 19 29 56 78
- Being the guard is tense: P46 "paranoia" P56 P75(chases)
- One more round / time flies: P39 45 79
- Host settings: P13. Balanced: P49
Wishes/complaints inside positives:
- More maps: 10 (P15 17 20 23 40 56 68 69 77 79); more content P22 P70; hide-and-seek mode without painting P75, modes P13
- Performance: 8 (P6 10 14 18 26 29 37 47); crashes P16 (lobby full 8) P22 P64
- Cutting: P29 (tremor in hands, 10+ minutes) P37 P65; not hard: P41 (lower mouse DPI) P43 P61
- Cell minigames too hard/long: P8 P25 P77 (tetris too hard, sliding ok, memory easy but far too long)
- Items hard to find: P25 P57 P60 ("searching makes it incredibly obvious who is a thief")
- NPC tells: visitor put down starts walking at once, player hesitates P18; dark room test P53 (NPC runs out and walks, player walks in the dark); achievement as x-ray P22; spawn points known P56
- Falling/jumping out of map puts you somewhere at random, used as escape P49, "overpowered, too many" P77
- Guard stuck/leaving: remaining guard loses P77 (fixed 22 Dec); thief locked in security room without card P18 (asks for a spare card)
- "The swap after a couple of seconds" irritating for security P18 (cameras change by themselves? guess)
- No key rebinding P18; want NPC/player ratio P18; confirmation before Main menu, came back as ghost with nothing to do P4
- Guard suggestions: after 5 s watching on camera tag as visitor P25; guard disguise as visitor once or twice P77; max 1-2 items per thief P77; let guard see painting P77; only one can hold an item criticised P15
- More skins P77 N10; few players P83; tutorial forced = good P54
- Comparisons: SCP P21; Michael Myers game P60; REPO, Lethal Company N10; Among Us P6; Perfect Heist 2 N64
Developer replies to reviews (7 read; names never copied): public lobbies live a couple of hours after launch reviews on 16 Dec; "cutting step is way too strict"; host can set how many security players there are; only menu music could be switched off; paintings made with help of AI tools; carrying a roll: E opens door, hold F throws into van; "small team like ours".

## OFFICIAL PICTURES FROM THE UPDATE POST (22 Dec 2026), c019-c026 + animation frames in _work/gif/ (fetched with gm, unpacked locally)
- c019 display settings page: SCREEN: FULLSCREEN / GRAPHICS: HIGH / FPS LIMIT: 60 / VSYNC: AUTO / BACK. Menu: cream panel left with logo, blue glossy pill buttons, live 3D gallery scene right (thief carries someone overhead)
- c020 HUD new build: 5 portraits in gold frames with names, under each round icon(s) of carried items (tape, camera, paint + canvas, knife; roll in teal ring); clock 29:49 (so 30:00 clock used here)
- c021 TASK MENU (T): "STEAL ANY 3 OF THESE 5 PAINTINGS." five target pictures with next step in cyan under each ("PHOTOGRAPH THE PAINTING"); a roll with carrier + room ("KAI, TUNNEL 1"); "WHAT YOU NEED": TAPE, PAINT SET, CAMERA, CRAFT KNIFE, CANVAS ROLL, each with carrier (green name) + room, or "ON THE FLOOR" (yellow) + "KITCHEN". Room names seen: MAIN HALL, DANCE FLOOR, PHOTO GALLERY, KITCHEN, TUNNEL 1. Behind: "E EXAMINE THE PAINTING", 5 item slots numbered 1-5
- c022 results: "THE THIEVES WIN", 4 thieves dancing on plain mint stage, names, buttons STATISTICS / MAIN MENU / NEW ROUND; level sign "LEVEL 4-4 (or 44) +91 XP, 700 / 1950 XP", badge = gold star with wings
- c023 PUBLIC LOBBIES: search field, rows with lobby name + country code + players 5/8 + IN LOBBY (green) / RESULTS (yellow); REGION: NEARBY (purple), REFRESH, BACK
- c024 + gif: EASY CUT: label "1/4 - DRAG THE YELLOW ARROW TO THE RING"; order top (to right), right side (down), bottom (to left), left side (up); cut part turns green; camera locks frontal; first-person arm with yellow knife; whole demo cut takes 6.8 s
- c025 + gif: NEW TUTORIAL has 23 steps: 01/23 TRY THE CONTROLS "You're a thief. Blend in, steal the painting and reach the van. Walk toward the arrow. Try all five - any order: WASD walk, WASD+SHIFT run, CTRL crouch, SPACE jump, Q flip"; 11/23 PHOTOGRAPH IT "Select the camera with 2. Fit the whole painting in the frame and left-click. Lower it with E" ([LEFT CLICK] SHOOT [WHEEL] FRAME); next PAINT THE FORGERY "Lower the camera with E. Press B to paint a copy. Try the thick brush. Finish when the bar turns green"; cut 1/4..4/4; 16/23 GET THE ROLL OUT "Open the exit with E. Aim at the van, hold F and release. You can also jump in with the roll"; 20/23 ARREST THE SUSPECT "Carry the suspect to the yellow ring. Press E to arrest. Leave the cell door closed."; 21/23 A WRONG ARREST CAUSES CHAOS "You have three chances. Each wrong arrest costs one and triggers chaos. The doors open!"
  tutorial inventory: 5 numbered slots (1 tape, 2 camera, 3 paint, 4 knife, 5 canvas) + key slot = 6. Own small gallery: teal-green walls, parquet of white tiles, benches, drawers.
  Van sign: "JUMP IN WITHOUT A ROLL AND YOU'LL FALL!"; van door stands open at the exit, behind it only sky (gallery floats in the sky)
- gif arrest: guard lifts visitor (E), carries on shoulder, security room = blue walls, lime green cell back wall with 3 puzzle machines, screen + red alarm lamp above the cell, blue filing cabinets; yellow/black ring on floor, sign ARREST THE SUSPECT PRESS E; press E -> suspect drops through the ring and falls out of a hole in the ceiling into the cell (2 s, slapstick). Clock 29:53 at start.
- a roll is carried overhead with both hands (hands full, very visible)
- SLOPPY FORGERIES (3030560, Playful Systems LLC / ENJOYN GAMES, 13 Nov 2026): 94% of 69, recent 91% of 24; 6.99 USD (-25% 5.24); copy a masterpiece with the mouse in 3 minutes, 4-6 colours, 3 brush sizes, no undo, no fill, accuracy pixel by pixel, real-time bar; 50 "meticulously abstracted" paintings; FREE "Sloppy Friend Pass": one copy hosts 3 friends online; up to 7 friends online by join code; two mice on one PC; variants (Tiny Brush, Drawn and Quartered, Pointillism); time-limited assist tools (pins, grids); time-lapse replays as GIF, gallery of best forgeries, per-painting leaderboards; piano music that ends dramatically. Press quotes on page: Paste, Game Informer, GameSpot. => same painting task as Tontics but simplified pictures!
- THE MARVELLOUS MISS TAKE (327310, Wonderstruck, 20 Nov 2014): 81% of 132, Metacritic 69; 25 art galleries, 3 thieves, wandering guards choose routes on the fly, visitors can raise the alarm, gadgets, no violence, mouse control
- Gorillas Guild lists as "more like": Snapped In The Act!, Loss Prevention, A WILD HEIST, Monaco, Sneak & Snitch, Thieves Next Door, Red-Handed, Coppers & Thieves, Who Stole It!, Perfect Heist 2, Eggstraction. Typical playtime among reviewers "about an hour" (gorillasguild.com, 2026-12-25), 165 reviews 45%, 157 players
- No critic review anywhere: Metacritic "Critic reviews are not available yet", 0 user ratings (read 2026-12-25). GameFAQs refused (403). PCGamingWiki 404. Turkish + English extended searches: no press, no interview
- MECCHA CHAMELEON (4704690, lemorion_1224, 9/10 Jun 2026): 91% of 52,249 English, recent 97% of 20,112; 3.99 (US about 6, -40%); 15 million sold in 26 days, 3 million in a week, 10 million in 16 days (80.lv, 7 Jul 2026); peak 132,000 at once (Digitec via WebSearch); made in two months by two people (Schell Games blog 30 Jul 2026); PC Gamer 82/100: "fantastically satisfying ritual" hand camouflage with brush + eyedropper; negatives: desync, collision, crude UI, no quick match, no ping, no moderation; forced whistle stops passive hiding; public servers from launch; map workshop. => paint + hide + friends was THE hit of the year half a year before Tontics; the same two-people scale
- DECEIVE INC review PC Gamer (82/100): quibble = your own NPC animation isn't shown on your screen, so you can't judge your disguise; "no proximity chat, which would allow for fun mind games"; playing as a pair is miserable (3-player squads); 4 maps, 8 agents unlocked in ~8 h. NME: unique concept but squishy shooting, punishing progression; Shacknews: connection issues (WebSearch summary); OpenCritic 72 avg (WebSearch summary)
- Aftermath on Sloppy Forgeries (21 Oct 2026): paid article, not read. E3 2019 preview: 90 s per painting (sweetyhigh via WebSearch)
- 10-similar-games.md: writing now (status 01:05)
- 10-similar-games.md WRITTEN (01:15). Among Us 2.49 here, 92% of 384,605 English
## LOOKS (checked on the portrait rows of all 18 store pictures, 01:10): six looks only. Same player wears different looks in different rounds; two thieves can wear the same look at once (c002, c013). Wiki names Tony/Rosie/Gus/Nora/Bert appear in NO official picture or text -> unconfirmed; whether you choose or are dealt a look: not proven. c013 = 6 thieves (with 2 guards in c011/c014 = 8 players). Clocks seen: 58:01 55:08 47:43 44:45 39:35 34:14 31:38 26:11 14:50 14:19 (store) and 29:53 29:49 (update post) => 60 and 30 minute rounds used.
## CORRECTION (official task menu c021 + tutorial): FIVE things to find = tape, paint set, camera, craft knife, CANVAS ROLL (blank canvas to paint on; thin roll icon). The cut-out original becomes a separate PAINTING ROLL (thick roll, carried overhead with both hands). tontics.org wrongly says the canvas roll is created by cutting. Win for thieves: deliver the set number ("steal any 3 of these 5"). Guards win: every thief in the cell at once, or clock runs out. (Achievements + N/P reviews; "Museum Guardian: jail every thief before a single painting is stolen")
- Achievement numbers sum: 25%+ 12, 10-24.9% 6, 3-9.9% 11, under 3% 14.
- 03-progression-and-economy.md WRITTEN
- 05-story-and-characters.md WRITTEN
- 06-sound-and-music.md WRITTEN
- TUTORIAL STEPS PROVEN (animation in update post): 01/23 Try the controls; 11/23 Photograph it (slot 2 camera, E lowers); 12/23 Paint the forgery (B paints a copy, thick brush, finish when bar turns green); 15/23 Pick up the roll (off the floor with F); 16/23 Get the roll out; 20/23 Arrest the suspect; 21/23 A wrong arrest causes chaos. Not seen: 02-10, 13 (cut, picture only), 14, 17-19, 22-23.
- CHARGE = RIGHT MOUSE BUTTON (badge zoomed, c001/c010/c016); [T] was the older test build (c002, c015); since 22 Dec T = task menu. X = drop item (c003, c012). fan wiki "T or middle mouse" outdated.
- 07-controls-and-interface.md WRITTEN
- 02-content.md WRITTEN (check later: rooms from threads)
- QUOTE CHECK DONE for 02,03,05,06,07,10 (script quotes.py; achievements table compared row by row with source): loose quotes P77 P14 N24 N93 P18 corrected. ALWAYS run quotes.py after writing 08/09.
- Picture check: all 31 candidates + 30 frames viewed again 01:20-01:35; ONE marble David (cloth round hips), no second hero; screen above cell shows '...' before verdict (arr-073); van black, sign JUMP IN WITHOUT A ROLL AND YOU'LL FALL; Klimt Kiss in main hall + tutorial
- 01-gameplay.md WRITTEN (01:35). Word budget: 8,000-20,000 for all files; at 15,450 with 7 files -> keep the rest short, trim 01/02/10 at the end
- 08-what-players-liked.md WRITTEN
- 09-what-players-disliked.md WRITTEN
- images: 47 in images/ (31 candidates + 16 frames of the official animations, script frames.py); 04-art-and-look.md WRITTEN
- 00-overview.md WRITTEN
- 01:55 NEW RELATIVES (fetched with gm): It's An "Honest" Work (blackcoffeepanda.itch.io/honest-work, Godot Wild Jam #68, 2024, free, 1 player: forge 16 artworks, swap, score) = closest precedent for paint+swap; Caught on Paper (Godot Wild Jam #93 winner, wanted poster drawn from description); Relooted (Steam 3255890, 10 Feb 2026, 87% of 272, single player, 70 real African artifacts returned); Passpartout (Steam 582550, customers judge paintings, 87% of 2,619). WebSearch 25 Dec: no game found for reverse heist (bringing originals in), own laughter shakes figure, crowd judges forgery in stealth, persistent museum of players' fakes as targets.
- file 10 + 00 updated. File 11 must be called 11-how-ours-could-be-better.md. NEXT: write 11, 12, then trim (budget ~20,000 words), forum threads after 02:36
- 11-how-ours-could-be-better.md WRITTEN
- 12-sources.md WRITTEN (update after forum threads). ALL 13 FILES EXIST 01:55
- 02:03 50 PICTURES (048-050 = three more animation frames). gm check 056: form complete. Files 00, 04, 07, index.md updated. Rereading done for 00-09. NEXT: reread 10, 11, 12; quotes.py on all; ten random facts; after 02:36 one forum thread at a time (list in summary / requests.tsv PAUSED); then final report
- 02:20 second look at pictures: "concrete hall" = photo gallery (same three photos), adjacency of rooms added to 02, slots corrected (012 shows six + key), level sign "4-4", full update text reread (roll thrown into cell returns; toilet cabins open while carrying), tontics.org/shots are doubles of ours (it misreads 55% as 35%). File 11 extended (23 improvements, effort table, one evening). NEXT: forum threads from 02:36, then final check + report
- 09:27 THIRD TEAMMATE: 6 players' screenshots kept (051-056; from c032/c033/c036/c038/c039/c040): E "examine" = connoisseur pose (c038); guard bodies differ (c039 blond, white shirt); launch tutorial code 515; slot order differs; lift = toss and catch 0.6 s (animation). Second teammate's points applied: N9 not a bug (15), positive >12 h 8 written/11 all, MECCHA US 5.99 (appdetails cc=us), Perfect Heist 2 police tools labelled as search summary, Haunted Heist traps removed. Edits applied to 00-05, 07-11 (tmp/edits1.txt). OPEN: 12 sources, 2 forum threads after 09:33, quotes, check, advisor (once, before hand-in).
- 09:42 forum: 2 more threads read (358762728126679709 guards' jobs, three long cell tasks; 563676416987710043 lost-items box, over-the-bars, developer ideas list map/stamina/ranked). Achievement shares of 25 Dec taken from the cached achievements page into 01/02/03/09/12. Unsupported bits removed ("the green one", one-of-three puzzles, loophole 6, hidden achievements). quotes: only on-screen texts left; check complete (25,913 words, 56 pictures). NEXT: advisor once, then final report.
- 10:16 advisor (once) done and its gaps mended: charge key (right mouse button; T on 002/015), rating base, six captions, van wording, US prices in 10 (check had flagged regional prices). check: form complete, 56 pictures, 64 addresses; quotes: only texts read from pictures. FINISHED; only the final report is left.

## Lead's notes, 2 January 2027 (Claude in Omar's channel)
- Web pages can't be opened from this computer: its network settings refuse every ordinary site. From here on every check and repair works from the saved pages of December 2026, the reviews, the Steam news and the pictures, plus search results. What would need a live page stands under "Open points".

## Open points (January 2027, no web pages)
- Can a guard take a found copy down, or give an alarm at it? Saved pages (22 threads, update notes, five guide sites) name nothing. It would be settled by later update notes (store.steampowered.com/news/app/5644030) or later answers in thread 358763165798049640.
- How many teams (not single players) get a copy onto the wall or a roll into the van: no source; Steam counts only the player who did the step.
- Does a jump into the van with the roll also give "Delivery Complete"? Not in the update notes; the achievements page or a newer guide could tell.
- 17 of the 43 achievement shares of 25 December stand in no saved text (checker, round 2); steamcommunity.com/achievements/5644030 would show today's.
- One WebSearch on 2 January 2027 about guards and found copies gave only links to other subjects.
- Check 3 (fresh helper, 2 January 2027): PASS, exact corrections put in. The game is done. Not checked online, only against the saved material of December 2026: prices, review counts, later patches, and 17 of the 43 achievement shares, which stand in no saved text.
