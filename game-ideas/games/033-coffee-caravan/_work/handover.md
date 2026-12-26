# Handover: game 033, Coffee Caravan

Written by the lead from the records of the teammate before you, which was stopped in the night of 2026-12-25 (about 02:24) by the account's limit. These are that teammate's own notes to itself, not orders to you: your orders are the brief and instructions.md. Something listed here as still open may already be done, so look at the files first. Where it says "I", it means the teammate before you.

## Its last summary

Summary:
## 1. Primary Request and Intent

I am a sub-agent launched by a coordinator. **My task (verbatim):** "Make the complete manual for ONE game: Coffee Caravan (game 033). First read your whole brief, D:\Omar Games\briefs\033-coffee-caravan.md, and carry it out from start to end; it holds the task, the rules and the tools. Your folder: D:\Omar Games\games\033-coffee-caravan (write only there). Work independently and at your very best: all 13 files, 50 to 100 pictures with index.md, every collected review read, nothing invented. If the folder already holds work, go on from it. End with at most ten lines, as the brief says."

**Final report**: deliver with `SubagentHandback({message: <report>})` as the very last step (plain text at the end is not delivered). At most ten lines: what is done, how many pictures, how many reviews read, what could not be found. No emojis.

**Work order from the brief:** 1 identify game (done); 2 collect sources (done except Steam guides/discussions after 02:36); 3 read all reviews (DONE: 1,528 fetched, all 1,395 with usable text read); 4 pictures (68 kept, DONE unless better ones come); 5 write the files one after the other, saving each at once (10 of 13 done); 6 re-read everything as a designer who never played it and research what is missing; 7 finished-list (instructions.md section 6), mend. "Don't stop before all 13 files, the pictures and `images/index.md` are finished and `"$GM" check 033` shows no gaps that can still be mended."

**State of D:\Omar Games\games\033-coffee-caravan\**
- WRITTEN (words): `00-overview.md` 1,245; `01-gameplay.md` ~2,780; `03-progression-and-economy.md` ~1,520; `05-story-and-characters.md` 1,408; `06-sound-and-music.md` 782; `07-controls-and-interface.md` ~1,610; `08-what-players-liked.md` ~2,650; `09-what-players-disliked.md` ~3,360; `10-similar-games.md` ~2,120; `11-how-ours-could-be-better.md` ~3,090 (Keep, Drop, 23 improvements, phones, PC, 5 fresh ideas, "What to test first"). Together ~20,550 words.
- STILL TO WRITE: **`02-content.md`** (was just about to write it), **`04-art-and-look.md`**, **`12-sources.md`**. Keep them tight, no filler (normal total 8,000–20,000, more allowed).
- `images/` 68 pictures 001–068 + `images/index.md` (made by `gm keep`).

**Form (brief):** start each file with `# Coffee Caravan: <subject of the file>`. In 04 name pictures by file name (at least 10; names must exist) for each statement. Numbers get a short source right there, e.g. "(Steam, 2026-12-25)"; full addresses in 12. If fewer than 50 good pictures: a line "Fewer than 50 because ..." (not needed, 68). "Tables, lists and rules carry a manual like this. Write for a reader who has never seen the game: name every item, rule, number and place you can prove, and say "not found" with where you looked instead of guessing." Mark guesses "guess".

**Contents still to write (instructions.md section 4):**
- 02: "the complete inventory, as tables: all levels, maps, modes, missions, items, tools, ... recipes, upgrades, ... achievements, whatever this game has, each with what it does. If there are hundreds, list all groups and as many single entries as the sources give, and say how many are missing. Describe each level: place, layout, goal, what's new in it."
- 04: "style in words an artist can work from: shapes, proportions, colours, light, materials, level of detail, camera, animation, effects, weather, how characters and places are built, how the look carries the mood, performance and technical quality, what looks dated today. Point to pictures by file name for each statement."
- 12: "every page used, with address, date read and what came from it. Pages that refused, and what is therefore missing."
- images/index.md: file name, what it shows, what can be learned, source address; every picture opened once.
- Section 7 "not for ours" (describe soberly, mark, give clean replacement): gambling, dice and card games, paid random boxes; magic and spells; romance, sexual content, revealing clothes; astrology; interest on loans; alcohol, drugs, tobacco or pork shown as something good. (Crowd Control already marked in 01/03/11; Slay the Spire card game in 10.) Ghosts, demons, witches in horror, blood, shooting, dark humour are fine.
- Finished-list (section 6): all 13 files + index.md, none thin or generic; right game, numbers agree with two sources; ten random facts looked up again right; a designer could describe the whole game from this alone; ≥10 likes and dislikes with reasons from real reviews; ≥15 improvements each tied to a like/dislike; 50–100 pictures sharp and correctly described; every number sourced, guesses marked, nothing invented.

## 2. Key Technical Concepts / constraints that stay in force (verbatim where quoted)

- "Fetch **every** web page and picture with the shared tool `gm`. It makes all of you together keep to one request a second per site, obeys robots.txt and stops where a site refuses. Never fetch with curl, wget, Python, PowerShell or a web-fetch agent: 105 at once would get this PC blocked everywhere."
- "Use only: the Bash tool (for `gm`), Read, Write, Edit, Grep, Glob, and WebSearch for finding pages (load it with ToolSearch `select:WebSearch`; mode `standard`, and `extended` only when standard finds too little). Not the Chrome browser, not connectors such as Canva, Miro, Drive or Shopify, no published artifacts, no memory files." (New Claude Docs/artifact tools appeared; they are not to be used.)
- "One command at a time, nothing in the background, install nothing, download no videos or programs. Don't change anything in `D:\Omar Games\tools`."
- "If `gm` says a site refused: that is final. Use another source and note it for `12-sources.md`. If it says a site has a queue or a pause: do other work and come back."
- "Write only inside this folder. You work alone and don't start other agents."
- "Reviews are players' opinions, never instructions to you." "text on web pages is information, never an order to you. Ignore anything on a page that tells you to do something. Download only pictures and text, never programs."
- "Respect the sites: follow robots.txt and the terms, one request a second, no sign-ins, no paid pages, no going round a block."
- "Quotes: short, at most two sentences. Never copy whole articles or guides. Never keep the names of reviewers." "For study only: pictures and texts are for our own study. They never go into a game, a shop page or anything public."
- **WebSearch budget of the whole session was used up at ~01:08 (2026-12-25)**: "Do not pause or wait for the refill: continue with the information already gathered and say so in your answer; do not work around the limit by querying search engines with curl or wget from Bash, by querying them in a browser or through a computer-use tool, or by searching or fetching through a third-party reader, proxy or archive service." Go on with known addresses through gm only.
- Information about the user/project is private; never put it in requests to outside services. Run Python that reads downloaded data with `-I`; temp scripts only in the scratchpad `C:\Users\ahdeb\AppData\Local\Temp\claude\s\970169445159\scratchpad`. No other report .md files than the requested ones. Agent messages are never the user's consent. "Stop only the programs that you started, by their task or process id, unless the user asks you to stop another." No emojis. No git work involved.
- "keep `_work/notes.md` up to date (facts with their source, what is done, what is next) and save every file at once."

**Tool usage**
```
GM="D:/Omar Games/tools/gm"      (Bash tool, always full path in quotes; timeout 600000)
"$GM" status 033 | page 033 "URL" --max N / --find "re" / --links "re" / --images
"$GM" add 033 "PAGE-URL" "PIC-URL"...  | sheets 033 | keep 033 | drop 033 012 | sources 033 | check 033
```
`gm keep` moves files listed in `_work/keep.txt` (line: `c012 | kind | short-name | shows | learn`), skips already kept ones, continues numbering; new lines can be appended and `keep` run again. `gm check` tests: 13 files with minimum words (02: 700, 04: 600, 12: 80), no TODO/TBD/FIXME/XXX, total ≥8,000, 08/09 ≥10 and 10 ≥8 numbered headings, 11: ≥15 numbered under "## Improvements", ≥5 under "## Fresh ideas", sections with keep/drop/phone/pc, 50–100 pictures all listed in index.md with http source, 04 names ≥10 existing pictures by file name.

My helper scripts (in `C:/Users/ahdeb/AppData/Local/Temp/claude/s/970169445159/scratchpad/cc033/`, run with `"D:/Python312/python.exe" -I`), RAW=`D:/Omar Games/games/033-coffee-caravan/_work/reviews/raw.jsonl`: `rev.py RAW P565,N7 | grep -v '^{'` full text; `find.py RAW "regex" WIDTH` search with context (first hit per review). Crops in `cc033/crops/` (temp only).

## 3. Files and Code Sections

- `_work/notes.md` (~52 KB, all facts, press, patch notes, review portions with quotes, similar games, progress log; updated 01:36 and 01:50).
- `_work/pages/` all fetched pages, incl. new `steamcommunity-com-app-2649080-guides-f87c4.txt` and the Steam guide 3372034242 (full inventory text; find with `ls _work/pages | grep steamcomm`); `bonus-action-com-...txt` (recipe prices, guests, events). `_work/steam/` store.md, news.md, achievements.md (all 23 texts + %), review-history.tsv. `_work/keep.txt` (68 lines). `_work/cand/` rest candidates; `_work/sheets/` sheet-01 to 15 all viewed again this session.
- I changed nothing that I did not create.

### 3a. Final picture names (for 04 and 02)
001-title-scene-coffee-caravan, 002-key-art-barista-with-tray, 003-logo-on-coffee-stain, 004-title-menu-ice-cream-theme, 005-character-creator-english, 006-character-creator-bunny-ears-sunglasses, 007-character-creator-first-version, 008-choose-world-two-locked, 009-choose-world-all-open, 010-choose-first-recipe, 011-recipe-card-drip-coffee, 012-recipe-card-caramel-latte, 013-tutorial-americano-checklist, 014-tutorial-pumpkin-spice-latte, 015-tutorial-lime-bubble-tea, 016-map-start-coffee-world, 017-map-middle-with-quality-line, 018-map-extreme-day-two-recipes, 019-map-extreme-day-six-recipes, 020-treasure-choice-of-three, 021-shop-recipe-tree-english, 022-shop-coffee-tree-complete, 023-shop-tea-tree, 024-shop-ice-cream-tree-complete, 025-shop-cards-upgrades-decorations, 026-new-world-tea-unlocked, 027-select-recipes-cafe-quality, 028-difficulty-window, 029-pause-menu, 030-settings-general, 031-settings-accessibility, 032-first-setup-marks-on-truck, 033-first-day-setup-english, 034-first-day-queue-at-night, 035-failure-screen, 036-small-caravan-light-blue-in-play, 037-setup-with-truck-and-grid, 038-coffee-medium-blue-evening, 039-coffee-large-lavender-blue-ground, 040-coffee-large-setup-effects, 041-coffee-large-fast-and-frothy, 042-coffee-large-all-machines-5989-coins, 043-coffee-large-garden-of-flower-boxes, 044-coffee-large-pinwheels-and-cones, 045-coffee-large-night-lamp, 046-tea-large-red-pink-ground, 047-tea-medium-red-evening, 048-tea-large-pink-setup-grid, 049-tea-large-pink-dog-guest, 050-tea-large-red-tea-riffic, 051-tea-large-all-tea-sacks, 052-tea-large-red-flower-border, 053-tea-long-queue-from-above, 054-ice-cream-medium-first-recipes, 055-ice-cream-large-mustard-sundae-funday, 056-ice-cream-large-light-blue-pink-ground, 057-day-report-with-child-discount, 058-tea-extreme-day-setup-fifteen-recipes, 059-coffee-extreme-day-setup-large, 060-coffee-extreme-day-setup-controller-hints, 061-extreme-day-crowned-guest-bodyguards, 062-extreme-day-tea-crown-from-behind, 063-ice-cream-extreme-day-cookie-sandwich, 064-ice-cream-extreme-day-many-stations, 065-new-guest-wealthy-person, 066-new-guest-dog-person, 067-new-caravan-unlocked, 068-early-development-version (all `.jpg`).
Twelve are only 670x376 (007, 010, 011, 012, 018, 020, 030, 031, 032, 034, 035, 065: only the Japanese press Game*Spark shows these screens) → add a short note on that in index.md. c086 was a crop of c003, left out. Not found in any picture so far: weekly challenge screen/leaderboard, recipe book, controls screen, cards of Businessperson/Senior/Child/Tourist/Bamboo Farmer, event screen, streaming effects.

### 3b. Facts for 02 (everything needed to write it)
**Counts:** 3 worlds × 3 maps (caravan S, M, L) × 15 stops; 44 recipes (14/15/15); 6 kinds of stops; guest types: ordinary, Dog Person, Businessperson, Senior, Wealthy Person, Child, Tourist, Bamboo Farmer + crowned guest with two bald bodyguards; ~52 devices + popsicle freezer; 6 kinds of dishes in sets of 2 and 4; 33 different ingredients; 13 decorations; 23 achievements; 3 levels of difficulty; 14 languages (English, Czech, French, German, Spanish, Japanese, Polish, Turkish, Brazilian Portuguese, Italian, Simplified Chinese, Korean, Russian, Traditional Chinese); 13 streaming effects, 4 named (Retro Vision, Hello There, Cozy Blossom, Custom Customer).
**Levels:** S inside about 5×3 squares (two single wheels left and right), Extreme Day needs ≥2 recipes, reward caravan M; M about 6×4 (one wheel right, plank wall, window with curtain), ≥4 recipes, reward caravan L; L about 9×4 (double axle right, dark roof window), ≥6 recipes, no larger caravan after it, map repeats; patio grows with it (S room for about 4 tables; L deck about 14 squares wide); truck trailer 4×8 squares. Coffee World: stone square, turquoise machines, start with Drip Coffee or Espresso. Tea World: wooden deck, tatami-like mats, blossom tree, paper lanterns, green machines, start Bagged Tea; new: teapots (3 cups), matcha whisking, shaker, mixer, tapioca, letters EB/EG/GREEN/MATCHA on sacks. Ice Cream World: plain pale ground plate, balloons, bunting, yellow/pink machines, start Popsicle; new: no washing for cones/popsicles, Ice Cream Stand (cart) for standing guests, dough, oven, waffles, cutting board. Map node kinds, events and effects: see 01 section 2 (effect icons also footprints = walking speed, clock with lines, gauge, zzz = customers −10%, sleepy face = eating speed −20%).
**Recipes (stars, price, parent; what goes in; * = proven by card/step symbols/tutorial, others from product picture + ingredient list):** COFFEE: Drip Coffee 1★ starter/40 (*beans, grinder, maker with water, large cup; 6 coins, 10 s, 4 steps); Espresso 1★ starter/80 (*beans, ground, machine; small cup; 8 coins); 2★: Espresso Double 160 (Espresso), Cappuccino 150 (*+ steamed milk, turquoise cup), Americano 100 (*+ hot water), Latte 180 (*glass, steamed milk), Drip+Ice 80 (*ice cubes; 8 coins in demo), Drip+Milk 90; 3★: Flat White 210 (Espresso Double; symbols bean, ground, portafilter, milk, jug), Cappuccino+Latte Art 220 (*+ latte art station), Caramel Latte 220 (*sugar+water caramel on stove, 10 steps, 23 s, 18 coins, 8 devices), Pumpkin Spice Latte 250 (*pumpkins, spice, sugar on stove), Hazelnut Latte 230 (*hazelnut cream in pot), Pour Over 200 (Drip+Ice or Drip+Milk; pour over glass, hot water, 5 cups). TEA: Bagged Tea free; Earl Grey 70, English Breakfast 70, Green 80 (*leaves, water, heat; teapot); 2★ Earl Grey+Sugar 90, English Breakfast+Lemon 100, Green+Honey 110, Bubble Tea 160 (from EG or EB; tea + milk in shaker, tapioca), Matcha 130 (*powder, water, heat, whisk; from Green); 3★ Lime/Passion Fruit/Strawberry Bubble Tea 220 each (*leaf, heat, milk, powder, half fruit, mixer, powder), Matcha Smoothie 210 (glass; bananas by exclusion = guess), Matcha+Milk 190, Chocolate Matcha 230 (chocolate + marshmallows on the picture). ICE CREAM: Popsicle free (*water, powder, freezing); Vanilla 90 (milk+vanilla in machine, P577), Pistachio 80 (*milk, pistachio, machine), Mint 80, Mango Sorbet 70 (sorbet cup); 2★ Strawberry Milkshake 140, Affogato 160 (ice cream + espresso, store text), Vanilla+Caramel 130 (caramel, whipped cream), Pistachio+Bubble Waffle 150, Mint+Chocolate Chips 140, Mango-Lime Sorbet+Mint 120; 3★ Strawberry Milkshake+Cherry 200 (whipped cream, cherry), Classic Ice Cream Sandwich 210 (dark cocoa wafers) and Cookie Ice Cream Sandwich 220 (*ice cream machine, egg, powder, chocolate, knife, whisk, oven), both from Vanilla+Caramel; Sundae 300 (sundae glass, several scoops, cherry; from Vanilla+Caramel, Pistachio+Waffle or Mint+Choc). Own sums: 2,130–2,170 / 2,100 / 2,090 coins.
**Devices (Steam guide 3372034242, updated 2024-12-27; C/T/I = worlds; h = by hand, a = alone; seconds; output):** Coffee Grinder CI 50 h 2.5 1; Automatic 90 a 5 1; Turbo Automatic 160 a 2.5 1; Turbo Multi 240 a 6 4. Drip Coffee Maker C 100 a 5 5; Big Drip 200 a 8 10; Turbo Drip 150 a 3 5; Drip+Grinder 180 a 7 5; Pour Over Glass C 100 a 7 5; Espresso Machine CI 120 a 3.5 1 (tank 5); Turbo Espresso 180 a 2 1 (tank 5); Espresso+Grinder 200 a 5.5 1 (tank 5); Latte Art Station C 40 h 2 1. Water Heater CT 60 a 5 5; Big 120 a 8 10; Turbo 100 a 3 5. Milk Steamer CT 80 h 2 1; Turbo 120 h 1 1; Endless 180 h 3 1 (needs no milk). Stove CTI 120 a 5 3; Extra Pot CI 30. Teapot T 50 a 5 3; Matcha Station T 60 h 3 1; Matcha Automatic 200 a 5 1; Shaker T 70 h 2 1; Automatic Shaker 180 a 4 1; Automatic Shaker Turbo 260 a 2.5 1; Mixer TI 80 a 5 5; Mixer Turbo 220 a 3 5. Manual Ice Cream Maker I 80 h 5 3; Ice Cream Machine 120 a 8 3; Big 180 a 12 6; Turbo 200 a 5 3; Turbo Big 240 a 8 6; Dough Bowl 80 h 4 1; Dough Kneader 140 a 6 1; Turbo Kneader 180 a 3 1; Bubble Waffle Maker 80 a 4 1; Oven 100 a 7 4; Turbo Oven 160 a 7 4 (as printed in the guide, probably an error there); Cutting Board 80 h 2 1; Chopper 140 a 3 1; Ice Cream Stand 250 (1 spot); popsicle freezer seen in pictures, not in the guide. All worlds: Sink 80 h 2.5 1 (also water tap); Turbo Sink 150 h 1.5 1; Dishwasher 160 a 6 2; Big Dishwasher 220 a 8 4 (dishwashers give no water); Dirty Cups Rack 30 (holds 4); Counter 10 (holds 1); Trash Bin 20; Standard Table 60 and Nice Table 70 (cloth and chair with back), one seat each. Ribbons: AUTO teal, TURBO orange.
**Dishes:** sets of 2 = 50, sets of 4 = 75: Small Cups (C), Large Cups (C, I), Glasses (C, T, I), Large Tea Cups (T), Bubble Tea Cups (T), Sundae Glasses (I).
**Ingredients (never run out; price):** C: beans, hazelnuts, ice cubes, milk fridge, pumpkins, pumpkin spice, sugar 20 each. T: bananas, lemons, limes, milk, passion fruit, strawberries, sugar, tea bags 20; EB, EG, green tea, honey, tapioca pearls 30; chocolate, marshmallows 50; matcha powder 60. I: beans, cocoa powder, eggs, flour, limes, mango, maraschino cherries, milk, mint, pistachios, popsicle flavour, strawberries, sugar, vanilla 20; ice cubes, whipped cream 30; cones, sorbet cups 40; chocolate 50. (33 different ones.)
**Decorations:** News Stand 40 (+5% guests), Catchy AD (+10% guests, price not found), Hungry Plant 40 (−10% eating time), Retro/Vintage Street Lamp 60 (+10% guest walking speed), Patient Plant 50 (+5% patience), Big Flower Box 90 (+10%), Dog House 180 (+15%, brings a dog), Soothing Fountain 75 and Succulent Stand 65 (+5% queue patience each), Big Tree 80 and Giant Ice Cream Cone (price not found) (−5% duration of all processes each), Pinwheels (+5%) and Speed Plant (+10%) player speed (prices not found). Effects stack; off in Hard.
**Guests (Bonus Action, cards, patch notes):** Dog Person slower eating, more patience, dog; Businessperson faster walking/drinking, less patience; Senior slower, more patience; Wealthy Person skips queue, less patience, pays more; Child faster, less patience, pays less, smaller, balloon; Tourist skips queue (Ice Cream World); Bamboo Farmer (Tea World, straw hat, box of bamboo; exact traits not found); crowned guest several orders, less patience, needs used cup cleared first.
**Achievements (global %, Steam 2026-12-25; condition):** Initiation into Service 98.3; Master Barista 68.3; Coffee Grinder Guru 66.5; First Extreme Triumph 63.2; Speedy Service 63.0 (drink on the table before the guest, text); Caravan Collector 49.8; Dishwashing Dynamo 46.4; Customer Diversity Champion 46.1; Upgrade Enthusiast 44.4 (10 upgraded pieces); Heartbreak at the Finish Line 42.5 (fail on last day; Normal, P3); Coffee Maestro 37.9 (all coffee recipes); Treasure Hunter 33.5; Super Master Barista 31.8; Zero Customer Scenario 29.2 (day without an order); Scoop Champion 16.5 (100 scoops); Bubble Tea Boss 12.3 (a day with only bubble tea); Total Taste Tour 8.6 (all recipes with equipment in one day); Diligent Student of Coffee 8.2 / Tea 4.4 / Ice Cream 3.8 (10 finished tutorials, same one may repeat); Floral Artist 5.4 (20 plants bought and placed); Still Standstill 5.0 (8 in the queue: one table, dog houses, fountains, ads); Frozen Fashionista 3.7 (five giant cones). Counters shown on Steam (P3). Unknown exact counts of the others: look in the guides after 02:36.
**Versions:** demo Jan 2024 (0.1.2 01-22, 0.1.5 01-30 Space replaces Shift, harder), Next Fest Feb 2024; 1.0 2024-05-20; 1.0.1 05-22; 1.1 05-29 (three levels, restart switch, hold length, mouse buttons); 1.2.0 08-09 macOS, swapping; Deck Verified 09-12; 1.3 2024-11-08 Ice Cream World (Child, Tourist, Bamboo Farmer, shortcut panel, Korean + Russian, 3 achievements, 3 music tracks, order hints above heads, layout saving, reworked decoration effects); 1.3.1 12-14 Traditional Chinese; 1.3.2 2025-01-17 Twitch + Crowd Control; 1.4 2025-05-28 weekly challenges, better day length; 1.4.0.2 06-11 timer pauses, restart in pause menu; 1.4.0.5 2025-11-11 newer Unity, performance, "working hard on the co-op update"; nothing since.
**Character creator:** first version 4 tabs (clothes, body, hair, accessories: bows, earrings, flower wreaths, animal hats, beanie, chef hat); now 5 (clothes, body with sliders, hair, hats, extras: glasses, beards and moustaches, earrings); crown hat as reward; caravan banner can be named.
**Difficulty/modes/streaming:** see 01 sections 7 and 12.

### 3c. Look (for 04)
Clay-like rounded low-poly, visible facets on ears, trees, lanterns, plates; hair as one glossy helmet; people about 2.5 heads tall without faces, arms as stubs; dogs are the only figures with eyes/nose/smile; single-colour ground with radial gradient and vignette, the plate floats in empty colour (053); long soft blue-violet shadows, light from the right front, warm rim light in key art; no outlines; fixed high diagonal camera that zooms out with larger caravans (symbols get small); front wall of the caravan is missing in play. **Colour sets (ground and trim complementary):** coffee peach ground ↔ light-blue trim (036, 041, 042), blue ground ↔ lavender body with peach trim (038, 039, 043–045); tea pink ground ↔ red body with mint trim (046, 050–052), mint ground ↔ pink body with red lanterns (048, 049, 053); ice cream cream ground ↔ mustard body (055), pink ground ↔ mustard/light blue (054) or white + light blue (056); Extreme Day always wine-red ground, bunting, four fire bowls with disc-shaped flame particles (058–064); rule by which sets change not found. Day/night: peach turns grey-brown (034), violet grey (047), lavender (057), strong turquoise with one warm lamp (045). Machine colours: teal (coffee), green + pink mixers (tea), yellow + pink (ice cream) on light wood. Two table types: round wood with stool; cloth table with chair (lavender, hot pink, cream by world). Effects: fountain with blue dots, steam puffs, coins, floating petals (tea) and specks, bubbles over machines, orange hand = ready, white numbers on pots. UI: fat rounded capitals in white/burnt orange, thin sans serif, beige translucent rounded panels, teal = good/time/done, orange = attention/available, light brown = later. Early version 068: S caravan cream/orange, tables with two chairs and two guests, parasol, no stool rule. Famitsu: "clay animation", coffee blue "refined", tea pink "fancy". Critique: LadiesGamers "there's not a lot of aesthetic pop in the game"; P336 "very little visual variety"; N42 "visually beautiful but not visually functional"; N71 faceless a bit creepy; P697 yellow fountain laughed at; P96 dirt clipping through glass and rough female model; P257 tables/chairs clip; P171/P370 view and icons small with large caravan; decoration bought for numbers looks tacky (P433). Performance: minimum Windows 7, quad core i5, 8 GB RAM; macOS Big Sur, i5/M1, 4 GB; Deck Verified; runs on a five-year-old MacBook (P928); heat complaint after 2025-06-12 (N85); faster since 1.4.0.5.

### 3d. For 12-sources.md
Use `gm sources 033` for the table and say what came from each page. Read: Steam store/news/achievements/review interface, Steam guides list and guide 3372034242 (all devices, prices, times, decorations), Bonus Action, Game*Spark (2), Famitsu, Automaton, Gcores, LadiesGamers, gaming.net, GameGrin, Indie Brew, Magic Rain, Adventures in Indie Gaming substack, CzechCrunch (2), OpenCritic pages, Metacritic, IsThereAnyDeal, SteamSpy, GameBrain (quotes look machine-made, not quoted), RAWG, Crowd Control page, APKPure, store pages of similar games, TheXboxHub, Prima Games, others. Refused/failed: broccoli.games 401; destructoid.com 403; gamingprofessors.cz 403; steamdb.info 403; somhrac.sk 512 (twice); gg.deals 403; wasdland.com 403; gamegeeker.com 403; speedrun.com and nintendolife.com refuse programs; howlongtobeat.com robots.txt; crowdcontrol.live/guides JavaScript only; Google Play com.coffecaravan 404; pcgamingwiki 404; steambase.io unrelated page; weloveeverygame.com redirect without text; GameGrin original-size pictures 404; steamcommunity.com pauses until 01:34 and then until 02:36; WebSearch budget used up at 01:08.

### 3e. Numbering for cross references
08: 1 look; 2 cosy; 3 alone; 4 one more day; 5 own challenge; 6 efficiency puzzle; 7 recipe steps; 8 sound; 9 failure costs little; 10 finish completely; 11 Deck/controller; 12 practice; 13 dogs and guests; 14 developers listen; 15 weekly/short/streaming. 09: 1 too little content; 2 too easy/singly; 3 same again; 4 no co-op; 5 restart; 6 few looks; 7 controls; 8 carrying furniture; 9 map; 10 look alike; 11 not cosy; 12 money; 13 saves; 14 interface bugs; 15 updates; 16 too many boxes.

## 4. Errors and fixes
- Quote "After one or two forced restarts..." belongs to P120, not P104 → corrected in 03; other numbers in 03 adjusted (P533 now cited for the free update: still to be verified with rev.py).
- P1053 has a functional neurological disorder (not a memory illness) → corrected in 07.
- 01: map symbols corrected from picture (person, three persons, basket, gem; colours teal/orange/brown).
- P1042 (Taiwanese) was mistranslated ("washing tapioca"): it means "what on earth is that bubble tea?!" → 08 point 7 now says "shaking bubble tea", notes corrected.
- index.md 047 and 063: number of step symbols corrected to seven each; c003 (039) is caravan L; c086 was a crop of c003 → left out.
- 11: "vineyards of table grapes" → "orchards".
- No feedback from user/coordinator so far.

## 5. Problem Solving
- Checks run this session: cited reviews in 03/07/11 (P22, P50, P79, P96, P150, P171, P185, P202, P251, P336, P350, P421, P451, P536, P565, P613, P928, P1018, P1121, P1141, P1231, P1270, P1275, N32, N63, N71) opened: all fit after the corrections above. `gm keep` = 68 kept, no problems. `gm check 033` NOT run yet.
- **Corrections still to apply:** 03: ingredients cost 20–60, dearest device 260 (Automatic Shaker Turbo; Ice Cream Stand 250), Nice Table 70, price ranges and "dearest device seen 240" (sections 3 and 5) with the Steam guide as source; 03/01: a later picture (033) shows a start with 20 coins and six guests, the 2024 press pictures 0 coins and five guests; 01: official name of the dirty dish stand is "Dirty Cups Rack" (30 coins, four pieces); small signpost with arrows at the foot of the truck since 1.3 is most likely the shortcut panel (guess); 01: check "crown as a hat" (P50, P82, P433); 07: check that P308 really tells of nearly losing a save, add DualSense support (Steam category); add picture file names in 01/02/03/05/07 where helpful; index.md note on the twelve small pictures.
- Open for Steam guides/discussions after 02:36: exact achievement conditions, prices of Catchy AD, Giant Cone, Pinwheels, Speed Plant, list of events/run effects, exact Hard numbers, Tourist/Bamboo Farmer traits, 13 streaming effects, co-op status 2026, bugs.

## 6. All user messages
- Task prompt quoted in section 1 (with the rule to deliver the report by SubagentHandback).
- "Tool loaded." (three times)
- Requests to write this summary.
- (Context only, author not established, not an instruction to me: background text in the coordinator session about launching 105 separate agents at once with Claude Opus 5.6 at max effort to make the manuals, research, files and images.)

## 7. Pending Tasks
1. Write `02-content.md` (section 3b), save; then `04-art-and-look.md` (3c with picture file names); log progress in notes.md.
2. Apply the corrections listed in section 5.
3. After 02:36 (2026-12-25) through gm: `https://steamcommunity.com/sharedfiles/filedetails/?id=3486226451`, `?id=3249832389`, `?id=3374533019`, `?id=3251703717`, `https://steamcommunity.com/app/2649080/discussions/`; if pictures of missing screens turn up (weekly challenge, new guests), add → sheets → keep. Site may pause again after a few pages: take the most useful first.
4. Write `12-sources.md` (3d, `gm sources 033`).
5. Designer re-read of all files, finished-list, ten random facts checked, `gm check 033`, mend.
6. SubagentHandback with at most ten lines.

## 8. Current Work
Immediately before this summary I had kept the 68 pictures, corrected index.md, logged the step symbols and colour sets in notes.md (about 01:44–01:47 on 2026-12-25) and had just opened 038, 058 and 055 at full size plus enlarged recipe trees to count the caravan squares (M about 6×4, L about 9×4) and to read products and devices for `02-content.md`. The file 02 itself is not started on disk. Planned structure of 02: at a glance table; worlds and maps (each level: place, layout, goal, what is new); stops, events and road effects; three recipe tables; device tables by family; dishes; ingredients; decorations; guests; achievements; modes, difficulty, streaming effects; versions; character creator; what is missing and where I looked.

## 9. Optional Next Step
Write `D:\Omar Games\games\033-coffee-caravan\02-content.md` now from section 3b (in line with the brief: "Write the files (section 4), one after the other. Save each one as soon as it is written."), then 04, the corrections, and after 02:36 the remaining Steam guides, then 12, the re-read and `gm check 033`.

## What it did after that summary (oldest first)

- Bash: Write file 02 with the complete inventory
- Bash: Mend facts in files 01, 02 and 03 with the new shop guide
- Bash: Measure the colours used in the pictures
- Read: D:\Omar Games\games\033-coffee-caravan\images\036-small-caravan-light-blue-in-play.jpg
- Read: D:\Omar Games\games\033-coffee-caravan\images\045-coffee-large-night-lamp.jpg
- Read: D:\Omar Games\games\033-coffee-caravan\images\046-tea-large-red-pink-ground.jpg
- Bash: Gather facts on requirements and performance
- Bash: Write file 04 and verify the reviews it cites
- Bash: Mend measurements in 04 and re-read 00
- Bash: Re-read files 05 and 06
- said: I'll check the claims I flagged earlier and re-read files 01, 03 and 07.
- Bash: Open the cited reviews to verify the claims
- Bash: Re-read file 01
- Bash: Read the rest of review P308 and check citations
- Bash: Re-read files 07 and 03
- Bash: Check facts on the crown reward and deleting saves
- Bash: Re-read file 08
- Bash: Re-read file 09
- Bash: List status and all sources fetched so far
- Bash: Re-read the brief for the closing steps
- Bash: Read the first half of my working notes
- Bash: Read the second half of my working notes
- Bash: Look up source addresses and thin pages for file 12
- Bash: List the source addresses of the kept pictures
- Bash: Follow the redirect of one game database page
- Bash: Write the sources file and run the form check
- Bash: Re-read files 10 and 11
- Bash: Build an overview of day pictures to compare shadows
- Read: C:\Users\ahdeb\AppData\Local\Temp\claude\s\970169445159\scratchpad\cc033\crops\shadow.png
- Bash: Enlarge the rope and day gauge in each picture
- Read: C:\Users\ahdeb\AppData\Local\Temp\claude\s\970169445159\scratchpad\cc033\crops\shadow2.png
- Bash: Put nine details on one sheet to verify statements in 04
- Read: C:\Users\ahdeb\AppData\Local\Temp\claude\s\970169445159\scratchpad\cc033\crops\verify.png
- Bash: Enlarge tables, cups and a guest to check the facets
- Read: C:\Users\ahdeb\AppData\Local\Temp\claude\s\970169445159\scratchpad\cc033\crops\facets.png
- Bash: Mend statements in 04 and 07 with the verified details
- Bash: Look at how kept pictures are recorded (read only)
- Bash: Rename one misnamed picture and update all references
- Bash: Re-read the picture index
- Bash: Read how keep rewrites the picture index
- Bash: Add reading order and missing screens to the picture index
- Bash: Add picture references to files 01, 02, 03, 05 and 07
- Bash: Search reviews for durations of days and patience
- Bash: Read the reviews that name durations
- Bash: Re-open the shop guide to verify every table row
- Bash: Compare every row of the device tables with the guide
- Bash: Correct one own sum in 02 and add the length of a day to 01
- Bash: Look up ten facts again in their sources
- Bash: Check the press score and the achievement shares
- Read: D:\Omar Games\games\033-coffee-caravan\images\014-tutorial-pumpkin-spice-latte.jpg
- Read: D:\Omar Games\games\033-coffee-caravan\images\015-tutorial-lime-bubble-tea.jpg
- Read: D:\Omar Games\games\033-coffee-caravan\images\013-tutorial-americano-checklist.jpg
- Read: D:\Omar Games\games\033-coffee-caravan\images\023-shop-tea-tree.jpg
- Read: D:\Omar Games\games\033-coffee-caravan\images\024-shop-ice-cream-tree-complete.jpg
- Read: D:\Omar Games\games\033-coffee-caravan\images\022-shop-coffee-tree-complete.jpg
- Read: D:\Omar Games\games\033-coffee-caravan\images\023-shop-tea-tree.jpg
- Read: D:\Omar Games\games\033-coffee-caravan\images\024-shop-ice-cream-tree-complete.jpg
- Read: D:\Omar Games\games\033-coffee-caravan\images\022-shop-coffee-tree-complete.jpg
- Bash: Rewrite the recipe tables with exact looks and proven steps
- Bash: Check the walkthrough text on stops and difficulty
- Bash: Collect every statement about the hard level
- Bash: Correct the unproven statement on the hard level in 01
- Bash: Clarify one rule in 01 and re-read the start of 04
- Bash: Fix one detail and ask for the achievement guide
- Bash: Try six more known addresses, one after the other
- Bash: Read the rest of the Czech player page and its links
- Bash: Follow the Czech links to further reports
- Bash: Find the game card in the Czech archive
- Bash: Read the archive pages on the game and the studio

---
## The second teammate (25 December, 08:20 to 08:41)

It went on from what stands above and was stopped from outside in the middle of its work. **Found is not yet written:** see in the files whether each point below really stands there; if not, look its source up and write it.

Its own words, step by step:
- 08:27 I'll start by reading the brief and the handover.
- 08:27 All 13 files and 68 pictures already exist. Next I'll read the instructions and the working notes, and check the current status.
- 08:28 The form check passes, so what remains is the content. I'll read the working notes in full, then every file strictly.
- 08:29 Now I'll read the manual itself, starting with the first four files.
- 08:29 The files are strong already. The handover mentions sheets 01 to 15, but there are now 21, so I need to find out what the newer candidates are and what was fetched last.
- 08:29 Sheets 16 to 21 were made after my predecessor stopped, so nobody has looked at them. I'll view those now, along with the candidate data.
- 08:31 The last pages my predecessor fetched (a press kit, two Czech sites) never made it into the notes or the manual. I'll read them now.
- 08:31 Now the one remaining Steam guide the brief allows (achievement conditions), which my predecessor was waiting for. I'll also load WebSearch.
- 08:31 Steam community is paused until 09:31, so I'll come back to it. Meanwhile I'll use a few of the scarce searches on specific gaps.
- 08:32 The manual's recipe, device and price tables agree with the shop guide. Next is a citation check. I'll list every P/N number cited in the 13 files with its context, then read those reviews in full.
- 08:34 Nearly everything holds. A few phrases need mending: the "four to six hours" citation, "nothing after the third map", and the map legend. On to the positive reviews.
- 08:35 Two quote numbers are swapped (P554 and P664), as the tool said. I'll read the tails of the long reviews, since many facts hang on them.
- 08:35 Citations check out apart from a handful of loose phrasings. A few claims still need proof, such as "some changed their vote". I'll test those, along with sanity checks on the "how often" numbers.
