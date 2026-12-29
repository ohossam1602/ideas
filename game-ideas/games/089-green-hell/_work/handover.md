# Handover, Green Hell (089): after step B1 (00, 01, 02, 03, 07)

## Done
- `00-overview.md`, `01-gameplay.md` (23 sections), `02-content.md`, `03-progression-and-economy.md`, `07-controls-and-interface.md`: written, quotes checked with `tools/gm quotes`, read once more whole. The one quote the tool still shows ("Allows to save a game", 07) was read from picture c008; leave it.
- `08` and `09` come from step A (all 1,988 reviews read and counted). Mended by B1: 08 point 19 (five fixed levels); 09 point 3 (bricks of a mud wall), point 5 (length of a day), point 10 (where cats come from), point 18 (fire draws natives, since 8 February 2019). `cmp.py`: 0 bad afterwards.
- The studio's 198 posts read from the oldest to the newest; about 66 web pages fetched, 61 saved; 23 searches. All four guides allowed on steamcommunity.com are used up.

## Where things are
- `_work/notes.md`: facts from players sorted by file (first part); `## C. Facts from the news` with dates; **`## D. For the second writer`**: people, prizes, scores, talks, poster and newspaper texts, tribes, pictures worth keeping; `## Open points and blockers`.
- `_work/pages/w1-*.txt`: the pages read, as facts written down by hand (WebFetch gives no word-for-word copy). Quote from them only what stands there in quotation marks. For 05: `w1-pindrop-collectibles` (notes, recordings, all 78 legend stones), `w1-knoef-trophies`, `w1-steamah-achievements`, the wikipedia page. For 04 and 06 and the makers' thoughts: `w1-gamedeveloper-interview`.
- `_work/steam/`: store, achievements, news. `_work/cand`: candidate pictures. The five files name pictures as "picture c008", "c003", "c014", "c016", "c019", "c031", "c040", "c045", "c065": when you rename them into `images/`, put the new names into 00, 01, 02, 03 and 07 (find them with `grep -n "c0[0-9][0-9]" 0[0-7]*.md`).
- `_work/counts.md` and `_work/tmp/r2`: the review codes. Inside r2 `cmp.py` compares 08 and 09 with the codes. Never run `build.py` there. If you reword a sentence with a figure in 08 or 09, look at cmp.py's message and mend `inside.json`.

## Pointers that already lead into your files
- 02 sends to **05** for what the four visions and the two endings tell. 02 has only the steps.
- 01, section 21, sends to **06** (section 14 names the sounds in a word each) for the sounds of the dangers (rattle, crackle, growl, whispering voices, screams).
- 08 and 09 wait for `## The press`.

## The old questions: answered, and where
| Question | Answer |
|---|---|
| How fast needs fall, health and strength | 01, section 5 (three speeds; from the game's files) |
| Wounds and illnesses with causes and cures | 01, section 7 |
| Gains and losses of sanity, thresholds 40 and 20 | 01, section 8 |
| Length of a day | 01, section 4: sources differ (42 real minutes by the files, 24 by players) |
| Skills, weapons, armour | 01, section 13; tables in 02 |
| Where cats and natives come from | 01, sections 14 and 15: fixed places, camps, visits, patrols |
| Death and saving | 01, section 19; 07, "Saving" |
| What vanishes, how long food keeps | 01, sections 6 and 10 |
| Plants, mushrooms, animals, fish, recipes, buildings | 02 |
| Land, places with coordinates, order of the story, tools | 02 |
| Spirits: legends, trials, points | 02 |
| Seven challenges | 02 |
| Keeping and breeding animals, garden | 01, section 17 |
| Which answer gives which ending | 02, after the story table |
| Engine, versions, sales, prices | 00 and 03 |
| Notebook, signs on the screen, options, console and VR versions | 07 |
| "Survivors" of 2026 | they are copies sold (03) |

## Still open
- **Numbers:** which fixed level uses which speed of the needs; what running adds; what a leech costs in sanity per minute; men in each wave of the Ritual of Flame; time limits of the challenges today; the gain of each skill level; size of the land in metres.
- **Lists:** costs of buildings added since 2022, about 240 rows of food values, about 20 crafting recipes, 18 names of achievements, the 15 plants that grow in boxes. PinDrop holds most of them in interactive pages that don't come back as text.
- **Rules:** what one loses dying alone in survival mode; whether the hardest level still limits saves (one player, 2019: four); whether food rots while nobody plays (N862, N863).
- **Consoles:** no list of pad buttons, no table of which addition came when.
- **For you to research:** the story in the order of time and who caused what; what Spirits adds to it and who leads Jake there; real peoples, illnesses and medicines behind it; what critics said about the picture of the natives; how the jungle was made (scans, photographs); how sound and music were made; rivals; press reviews. The firm's name in the story appears in none of the pages read.

## Where players contradict each other
Hard or easy (09, points 4 and 19). Raids or no natives at all (09, point 18). Leeches and sanity as best idea (08, points 7 and 16) or worst (09, point 6). Co-op smooth (P739, P908) or broken (257 N). The studio praised for free years or blamed for old faults (09, point 20). Spirits better than the story (P455, P457, P564, P606) or plain grind (P290, P864, P918, N434, N624). Length of a day, number of maps, load of the sledge: both figures stand in 01 and 02.

## The second writer has to make
- `04-art-and-look.md`
- `05-story-and-characters.md`
- `06-sound-and-music.md`
- `10-similar-games.md`
- `11-how-ours-could-be-better.md`
- `12-sources.md`
- `images/` with `images/index.md`
- `## The press` in `08-what-players-liked.md` and in `09-what-players-disliked.md`
