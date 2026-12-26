import sys; sys.path.insert(0, 'D:/Omar Games/games/019-aquarist/_work/tmp')
from edit import apply
G = 'D:/Omar Games/games/019-aquarist/'
apply(G+'00-overview.md', [
('''27 with text and subtitles; full voice only in English and Polish. Switch and Xbox: 9 languages''',
 '''27 with text and subtitles; the store table marks full audio for English and Polish, but no voiced scene was found (see `05`). Switch and Xbox: 9 languages'''),
('''| Use of AI | The crossbred fish of the Laboratory add-on began as AI models: "a template that our 3D artists then modified". The sister game''',
 '''| Use of AI | Probably in the fish of the Laboratory add-on: a review suspects generative AI, and the developer answers that the first models were "a template that our 3D artists then modified", without saying "AI" (inferred). The sister game'''),
('''| Owners today | 20,000–50,000. A rough estimate; the official number of 2024 alone already reaches the top of it, so the real figure must be higher |''',
 '''| Owners today | 20,000–50,000, a rough estimate. The official 48,378 copies of April 2024 were counted before 12.6% refunds (about 42,000 kept), so today's figure is probably at the top of that range or above it (guess) |'''),
('''| Main story, early version 2022 | 8–20 | P16, P113, P239 |
| Main story today | about 16–30 | P458 27 h, P687 just over 30 h, P772 16 h |
| Everything, with add-ons | 50 and more | P724 "easy 40 hours", P836 53 h |''',
 '''| Main story, early version 2022–23 | about 10–20 | P302 under 10 h, P36 12 h, P102 14 h, P113 19 h, P91 20 h |
| Main story since the full release | about 16–40 | P772 16 h, P642 under 24 h, P458 27 h, P611 30 h, P687 just over 30 h, P724 "easy 40 hours of content" |
| Everything, with add-ons | about 50 to well over 100 hours on record of players who say they did it all | P814 52 h, P731 79 h, P761 113 h, P809 135 h |'''),
('''4. **A calm hobby feeling.** 23% of all good reviews use words such as relaxing, chill or cosy (own count over 958 texts).''',
 '''4. **A calm hobby feeling.** About 23% of the good reviews with text (190 of 844) say that it relaxes or calms them (own word count, checked by sample).'''),
])
apply(G+'01-gameplay.md', [
('''The studio left the whole tank without a limit on purpose, for freedom; tanks that are too full slow the picture down (P634)''',
 '''The studio set no strict limit for a whole tank on purpose, "since some computers can comfortably handle 50 fish, while others can handle 500" (answer to N174); tanks that are too full slow the picture down (P634)'''),
('''| Extras | Pearls, corals, the café, three pieces of scrap in the basement |''',
 '''| Extras | Pearls (sold, or shown in the exhibition), corals grown in the coral tank, the café, three pieces of scrap in the basement |'''),
('''`02-content.md` lists them with all contents.''',
 '''**Corals and pearls** (exhibition): corals put into the coral tank grow after two to three days (Steam guide 2932433349); a large tank "for coral fragmentation" followed in April 2023. Giant shells make pearls, coloured by painting the shell; the pearls "can be sold to earn money, or used to decorate the exhibition, which will increase the income from visitors" (patch note of 2023-04-04).

`02-content.md` lists them with all contents.'''),
('''you can **buy** them with the key G (developer answer to P750).''',
 '''you can **buy** them with the key G (developer answer to P750). Since April 2026 there are free hints too: "hints will appear next to the last 3 bones of a given skeleton" (patch note of 2026-04-04).'''),
])
apply(G+'02-content.md', [
('''statue puzzle with Viking figures, parrot with a letter, shells to find (October 2026).''',
 '''statue puzzle with Viking figures, parrot with a letter, shells to find (October 2026). Corals in the coral tank grow after two to three days (guide 2932433349); the patch note of 2022-04-21 says you can "reproduce corals and make them grow larger and larger". The pearls from giant shells are sold or hung up in the exhibition to raise the visitor income (patch note of 2023-04-04).'''),
('''- **On the map (own count, picture `080`):** 22 fish, 7 research plans,''',
 '''- **Upgrades:** wood and metal also pay for progress: "Loot wood and metal from wrecks to keep the station warm, power devices, and develop new technologies" and "Ability to upgrade your base and acquire new technologies" (store page of the add-on). What each of the 7 research plans unlocks and what an upgrade changes: not found (store page, news, two guides, reviews).
- **On the map (own count, picture `080`):** 22 fish, 7 research plans,'''),
('''| Halloween (2022, 2023) | pumpkin heads on all people, glowing pumpkins, backgrounds |''',
 '''| Halloween (2022, 2023) | pumpkin heads on all people, glowing pumpkins, backgrounds; in 2022 "only for a short period of time", offered again in 2023 |'''),
('''| Chinese New Year (2026) | 14 decorations, decorated places |''',
 '''| Chinese New Year (2026) | 14 "limited-time" decorations, decorated places; no return found up to December 2026 |'''),
])
apply(G+'03-progression-and-economy.md', [
('''| Spring 2022, end at the oceanarium | 12 h (P36), 14 h (P102), 19 h (P113), 20 h (P91), under 10 h (P302, 2023) |''',
 '''| Spring 2022, end at the oceanarium | 12 h (P36), 14 h (P102), 19 h (P113), 20 h (P91) |
| Early 2023 | under 10 h for "the entire story mode" (P302) |'''),
('''just over 30 h (P687), 40 h played casually (P724) |''', '''just over 30 h (P687), "easy 40 hours of content" played casually (P724) |'''),
('''| Tank built for sale | 192 $, 3,020 $, 5,741 $ seen; over 8,000 $ possible | pictures `032`, `033`, community |''',
 '''| Tank built for sale | 192 $, 3,020 $ seen; over 8,000 $ possible (there is an achievement for it) | pictures `032`, `033`; achievement list |'''),
('''breeding fish and growing corals and plants in the place where you are (P284, P358, P539);''',
 '''breeding fish and growing corals and plants in the place where you are (P284, P358, P539; corals grow after two to three days in the coral tank, see `01`);'''),
('''There is no login gift and no pressure to come back by date. Daily are: one turn at the prize machine, new coins, new cleaning jobs, café goods. Seasonal gifts at Halloween, Christmas and Chinese New Year were tied to the date at first; since December 2025 Christmas sets of earlier years come back. That is fair and should be copied as a principle.''',
 '''There is no login gift. Daily are: one turn at the prize machine, new coins, new cleaning jobs, café goods. Seasonal sets are tied to the date: the Halloween set of 2022 was offered "only for a short period of time" (it came back once, in 2023), and the 14 Chinese New Year decorations of February 2026 were called "limited-time" (no return found up to December 2026). Only the Christmas sets come back, since December 2025 also those of earlier years, "even if you weren't able to do so in previous years" (patch note of 2026-12-20). Copy that last rule for every season.'''),
('''| Fair price: named in about 77 good reviews (8%).''', '''| Fair price: about 54 good reviews (6%) call it fair or good value.'''),
('''| Price is a theme in about 20 bad reviews (10%).''', '''| Price is a theme in 11 bad reviews (6%).'''),
('''Adverts for own games inside a paid game (about 13 reviews)''', '''Adverts for own games inside a paid game (about 9 reviews, together with complaints about the add-ons)'''),
('''6. Keep: no pressure by date, no random boxes, big free updates.''', '''6. Keep: no daily login gift, no random boxes, big free updates. Let every seasonal set return.'''),
])
apply(G+'04-art-and-look.md', [
('''ceilings about 2.5 metres,''', '''ceilings about 2.5 metres (guess),'''),
('''| Thing | Quality |
|---|---|
| Glass | clear, thin dark edges, few reflections |
| Water surface | moving mirror from below, bright broken lines; very good in the oceanarium |
| Water in volume | a slight colour haze and bent view of the room behind (`073-supermarket-through-tank-glass.jpg`); dark comic-like outlines round bent objects are a fault, not a style |
| Light net on the ground | the same white net pattern on all sand and stone, also far from the surface; cheap but convincing |
| Bubbles | white flat dots in columns; from far good, near simple |
| Pouring water | pale blue puffs, looks ten years older than the rest |
| Corals | best models of the game: many kinds, rich colour, clean silhouettes |
| Plants | flat leaves, little variety |
| Wood, brick, concrete | good photo surfaces on PC, coarse on Switch (`029-basement-before-cleaning.jpg` against `030-basement-on-switch.jpg`) |
| Paper and goods | cardboard boxes, fish food tins with small invented labels; believable (`034-basement-goods-shelves.jpg`) |
| Skin and hair | plastic, hair as stiff strands |''',
 '''| Thing | Quality | Look at |
|---|---|---|
| Glass | clear, thin dark edges, few reflections | `003-dad-carrying-the-tank.jpg`, `006-first-tank-empty-panel.jpg` |
| Water surface | moving mirror from below, bright broken lines; very good in the oceanarium | `045-great-white-sharks.jpg`, `044-oceanarium-walkway.jpg` |
| Water in volume | a slight colour haze and bent view of the room behind; dark comic-like outlines round bent objects are a fault, not a style | `073-supermarket-through-tank-glass.jpg` |
| Light net on the ground | the same white net pattern on all sand and stone, also far from the surface; cheap but convincing | `053-ruins-columns-fallen-statue.jpg`, `092-coral-reef-wall.jpg`, `095-stingray-and-golden-dorado.jpg` |
| Bubbles | white flat dots and little rings; from far good, near simple | `003-dad-carrying-the-tank.jpg`, `045-great-white-sharks.jpg` |
| Pouring water | pale blue puffs, looks ten years older than the rest | `023-pouring-water-quest-list.jpg` |
| Corals | best models of the game: many kinds, rich colour, clean silhouettes | `086-coral-garden-spotlights.jpg`, `092-coral-reef-wall.jpg` |
| Plants | flat leaves, little variety | `087-planted-exhibition-tank.jpg`, `086-coral-garden-spotlights.jpg` |
| Wood, brick, concrete | good photo surfaces on PC, coarse on Switch | `029-basement-before-cleaning.jpg`, `030-basement-on-switch.jpg` |
| Paper and goods | cardboard boxes, fish food tins with small invented labels; believable | `034-basement-goods-shelves.jpg` |
| Skin and hair | plastic, hair as stiff strands | `004-dad-birthday-speech.jpg`, `024-friend-in-kitchen-ph-tin.jpg` |'''),
('''| Effect | Where |
|---|---|
| Light cones through water | tanks with strong lamps, sea |
| Haze that grows with distance | dives, since June 2023 stronger, to hide far edges |
| Diving mask edge | when going under water (October 2023) |
| Glow round bright things | everywhere; strong on neon fish and lava stones |
| Colour fringes and soft edges at the picture border | museum and oceanarium; can disturb (`058-museum-before-cleaning.jpg`) |
| Splash and dust at the hammer | dives, island |
| Day and night | only as a clock in most places; switch in the garden |
| Weather | none, apart from the bright cold of the Arctic |''',
 '''| Effect | Where | Look at |
|---|---|---|
| Light cones through water | tanks with strong lamps, sea | `086-coral-garden-spotlights.jpg` |
| Haze that grows with distance | dives, since June 2023 stronger, to hide far edges | `053-ruins-columns-fallen-statue.jpg`, `055-manta-ray-in-ruins.jpg` |
| Diving mask edge | when going under water (patch note of October 2023) | no kept picture shows it clearly |
| Glow round bright things | everywhere; strong on neon fish and lava stones | `090-glowing-coral-tank-castle.jpg`, `089-lava-rock-tank.jpg`, `049-cave-neon-tanks.jpg` |
| Colour fringes and soft edges at the picture border | museum and oceanarium; can disturb | `058-museum-before-cleaning.jpg` |
| Splash and dust at the hammer | dives, island | no kept picture caught it (patch note of April 2024: hit particles only on things that can be broken) |
| Day and night | only as a clock in most places; switch in the garden | `069-japanese-garden-day.jpg`, `070-japanese-garden-night.jpg` |
| Weather | none, apart from the bright cold of the Arctic | `078-arctic-base-snowmobile.jpg` |'''),
('''drops with many fish or many tanks (P314, P634), and in the Aztec place until repairs in the summer of 2026''',
 '''drops with many fish or in big tanks (P314, P634), and in the Aztec place until the repair of 18 May 2026 (a further small one on 13 August)'''),
('''| Heat | no limit on frames by default made cards run hot (developer answer to N105; N179 blames a driver crash) | reviews |''',
 '''| Heat | with no limit on frames by default, computers can run hot (developer answer to N105). One player reports an overloaded graphics card and a damaged driver, not heat (N179) | reviews |'''),
])
apply(G+'05-story-and-characters.md', [
('''| Voice | none |''', '''| Voice | none heard of (the store lists full audio in English and Polish) |'''),
('''office clothes, scarves, about a dozen looks |''', '''office clothes, scarves, about a dozen looks (guess) |'''),
])
apply(G+'07-controls-and-interface.md', [
('''Handling is the most frequent complaint of all bad reviews (29%, own count).''',
 '''Handling is the most frequent complaint of all bad reviews: about a quarter name trouble with placing, turning or pads (own count, read by hand; see `09`, points 1 and 6).'''),
('''R turns round one axis (November 2026) | L3 | L3 |''',
 '''R turns round one axis (November 2026) | L3 for one axis (same patch note: "L3 on the controller") | as Xbox; no console source |'''),
('''pad on or off, sprint switch, depth key. In Designer mode''',
 '''pad on or off, sprint switch, depth key; keys for interactions can be set too (patch note of 2022-03-17: "assigning custom keys to interactions correctly completes the task of using them"; P2: "Nous pouvons changer les touches"). In Designer mode'''),
('''**Motion sickness** is named in about 9 reviews (N54, N101, N139, N146, P99, P260, P675, P769).''',
 '''**Motion sickness** is named in 10 reviews (N54, N101, N139, N146, P99, P260, P423, P675, P769, P804).'''),
('''(complaint in about 26 reviews)''', '''(complaint in about 23 reviews)'''),
])
apply(G+'10-similar-games.md', [
('''the calm games with one clear idea reach 92 to 97%.''', '''most calm games with one clear idea reach 92 to 97% (Aquarium Designer 84%, FISHERY 82%).'''),
])
apply(G+'11-how-ours-could-be-better.md', [
('''| Pictures from AI, texts from a machine | 09-14, 09-15 |''', '''| 3D things that look AI-made, texts from a machine | 09-14, 09-15 |'''),
])
apply(G+'images/index.md', [
('''The smooth, too perfect look made players suspect AI models.''', '''The smooth, too perfect look made a reviewer suspect AI models (N149).'''),
])
apply(G+'_work/keep.txt', [
('''The smooth, too perfect look made players suspect AI models.''', '''The smooth, too perfect look made a reviewer suspect AI models (N149).'''),
])
