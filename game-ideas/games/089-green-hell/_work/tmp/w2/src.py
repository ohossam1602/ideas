import pathlib
D={
'bloxodes-animals':'Habits, sounds and places of all animals','bloxodes-bandages':'Dressings: cost and use','bloxodes-plants':'29 plants and mushrooms with values','bloxodes-stations':'Costs of shelters, fires, traps, stores',
'corrosionhour-blowpipe':'Blowpipe, darts, which animal sleeps','creepyjar-2023':'Money and copies of 2023','creepyjar-h1-2021':'Money and copies, first half of 2021','emm-archives':'Second list of plants, wounds, cures, warning sounds',
'gamedeveloper-interview':'Lead designer and art director on needs, sanity, screen, trade-offs','gameplaytips-crafting':'Recipes (2019)','gameplaytips-story-walkthrough':'The story step by step (2019)','gamepressure-300k':'300,000 copies in 2019',
'gamepressure-controls':'Only that keys can be changed','gamepressure-death-coop':'What one loses on dying together','gamepressure-diseases':'Wounds and illnesses','gamepressure-length':'No figure for the length','gamepressure-mechanics':'Contents only','gamepressure-sanity':'Rules of sanity','gamepressure-skills':'Twelve skills',
'gamepretty-legends2':'Legends and trial, Spirits part 2','gamepretty-legends3':'Legends and trial, Spirits part 3','gamerjournalist-beehive':'Bees','gamerjournalist-tame':'Taming, numbers of trust','gameskinny-legends1':'Legends of Spirits part 1','gameskinny-plants':'Plants in 2018',
'greenhellgame-husbandry':'The makers on keeping animals','insider-gaming-6m':'6 million copies','knoef-trophies':'Awards, endings, challenges, saving places','kosgames-soa-walkthrough':'Spirits step by step, points of trust; read a second time for its story','magicgameworld-controls':'Keys of the keyboard','mejoress-recipes':'Costs of tools and buildings (April 2024)','nintendo-uk':'Switch version, age rating',
'pindrop-animals':'Health, damage, number of places of each animal','pindrop-best-armor':'Armour in numbers','pindrop-best-axe':'Axes in numbers','pindrop-best-weapons':'Damage rules, skills','pindrop-campfire-ash':'Ash and its use','pindrop-collectibles':'All 205 finds: legend stones in full, first lines of notes and recordings, maps','pindrop-crafting-calculator':'Number of recipes, one building; asked twice, the rest does not come back as text','pindrop-fire':'Fire, fuel, rain','pindrop-fishing-rod':'Rod, baits','pindrop-food-planner':'Speeds of the needs, some food values','pindrop-grappling-hook':'Hook and its points','pindrop-guides':'Contents of the guides','pindrop-map':'Number of pins by kind','pindrop-story-locations':'Places and aims of the story','pindrop-weapons':'40 weapons and tools','pindrop-where-to-find':'Number of things and places',
'playstation-us':'PlayStation: price, age rating, subscription','prodigygamers-animals':'Stable, trust, breeding','steam-difficulty-2018':'Levels in 2018','steam-natives-spawn':'Where natives come from, by players','steam-ritual-of-flame':'A way through 50 waves','steam-sanity':'Sanity, by players','steam-soa-maps':'Maps of Spirits','steamah-achievements':'All first 40 awards with ways','uploadvr-coop-2023':'VR: playing together','uploadvr-pcvr-2026':'VR: two versions on PC','wand-map5':'Fifth map of Spirits','wikipedia-en':'Dates, scores, sales, start of the story','xbox-wire-2024':'Xbox Series version',
'bonusstage':'Review','progameguides-recipes':'56 recipes, second source','creepyjar-storage':'Sledge, lift, shelves, baskets','lightyellowsimple-plants':'Plants worth growing','capsulecomputers':'Review','corrosionhour-review':'Review; sounds, music','creepyjar-soa3':'Spirits part 3 in the words of the makers','culturedvultures':'Review; names of the two voice actors','edge-studio-profile':'Studio, team, how the jungle was made (Edge, October 2020)','escapist-starrupture':'StarRupture, for 10','exophase-achievements':'All 68 achievements with shares','game8-scum':'SCUM, for 10','gamemusic-ost':'Review of the music','gameskinny-review':'Review','gamespace':'Review','gamewatcher-cure':'Way to the cure','gamingbolt-interview':'Head of the studio on models, seasons, length (December 2019)','godisageek':'Review','metacritic-long-dark':'The Long Dark, for 10','metacritic-pc':'Metascore and 13 lines without names','nerdschalk-cure':'Omolu, fungus, cure, endings','nintendolife':'Review of the Switch version','opencritic-long-dark':'For 10','opencritic-raft':'For 10','opencritic-sons':'For 10','opencritic-the-forest':'For 10','opencritic':'Total and eight lines of papers','screenrant':'Review','skeleton-dancers':'Origin of the skeleton paint','steam-mia-survives':'Players on the end and the order of time','steam-soundtrack':'39 pieces with lengths, players of the music','techraptor-soa1':'Review of Spirits part 1','techraptor':'Review','thesixthaxis':'Review; the picture of the natives','tvtropes':'Story, persons, twist, jokes','uploadvr-quest-review':'Review of the VR version','vandal-achievements':'Second list of the 68 names','wikipedia-firewatch':'For 10','wikipedia-kambo':'What the frog cure really is','wikipedia-miasmata':'For 10','wikipedia-scum':'For 10','wikipedia-sons':'For 10','wikipedia-stranded-deep':'For 10','wikipedia-subnautica':'For 10','wikiwand-raft':'For 10','wikiwand-the-forest':'For 10','worthplaying-starrupture':'StarRupture, for 10'}
rows=[];seen=set();miss=[]
for f in sorted(pathlib.Path('_work/pages').glob('*.txt')):
    k=f.stem[3:]; a=f.read_text('utf-8').splitlines()[0].replace('ADDRESS: ','').strip()
    if a in seen: continue
    seen.add(a)
    if k not in D: miss.append(k)
    rows.append((a,D.get(k,'?')))
rows.sort(key=lambda r:r[0].split('//')[1].replace('www.','').lower())
print(len(rows),miss)
T='''# Green Hell: sources

## How this was read

- **Steam's own data** (store page, 198 news posts, achievements, reviews) were collected on 25 December 2026; they lie in `_work/steam/` and `_work/reviews/`.
- **Players:** 1,988 Steam reviews with text (1,000 negative, 988 positive), all read and coded in December 2026 (see the head of 08). Facts that only players name carry their number.
- **Web pages:** all read on 29 December 2026 with a reading tool that gives back what a small language model wrote from the page, not the page itself. Many were stored copies of the weeks before. So lists were compared across several guides, and only passages that came back as word-for-word quotes stand in quotation marks. What each page gave is written down in `_work/pages/` (w1 for the first half of the manual, w2 for the second), as facts and quotes, not as a copy.
- **Pictures:** 26 from the Steam store, 55 from players' public screenshots on Steam; the address of each stands in `images/index.md`. No new pictures could be fetched.
- **Which sources to trust for what.** Numbers of damage, needs and places: PinDrop, which reads the game's files (version 2.9.5); it is one source. Costs of buildings: two guides, which differ by one or two pieces. Story: retellings by players and fans; no source of the makers tells it.

## Steam

| Address | Read | What came from it |
|---|---|---|
| https://store.steampowered.com/app/815370/ | 2026-12-25 | Facts, price, languages, requirements, number of reviews |
| https://store.steampowered.com/news/app/815370/ | 2026-12-25 | 198 posts from July 2018 to December 2026: patch notes, plans, sales |
| https://steamcommunity.com/achievements/815370 | 2026-12-25 | Achievements with shares, as far as the page lists them |
| https://steamcommunity.com/app/815370 | 2026-12-25 | Players at that moment, screenshots |
| https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ | 2026-12-25 | Reviews |

## Web pages

| Address | Read | What came from it |
|---|---|---|
'''
T+=''.join(f'| {a} | 2026-12-29 | {d} |\n' for a,d in rows)
T+='''
## What could not be opened, and what is missing because of it

| Source | What happened | Missing |
|---|---|---|
| Fandom wikis, IGN, Eurogamer, GOG, StrategyWiki, YouTube, Neoseeker | known to refuse programs, not tried | the largest wiki of the game with costs of all buildings; films of play, so no sound was heard and no film scene seen |
| HowLongToBeat | not opened | a measured length; ours comes from players and makers |
| PCGamingWiki | no page of it came up in the searches | list of all options with their ranges |
| magicgameworld.com/?p=38551 | error at its site | nothing; the keys came from another page of the same site |
| wemod.com, list of achievements | error at its site | nothing; two other lists hold all 68 |
| last.fm, album page | error at its site | nothing; Steam lists all pieces |
| PinDrop, crafting calculator, food planner, map | open, but the interactive lists do not come back as text | costs of buildings since 2022, about 240 food values, about 20 recipes. For the footbridge and the floating frame the site itself shows no cost |
| Edge, studio profile | read through a press library | nothing |

**Not found, with the places searched:** how the jungle and its sounds were made (Edge, Game Developer, GamingBolt, news, a search for interviews); the wording of the visions and radio talks; what a leech costs in sanity per minute; the time limits of the challenges; the number of warriors in each wave of the Ritual of Flame; which fixed level uses which speed of the needs; buttons on pads; size of the land in metres; budget of the game. More: `_work/notes.md`, "Open points and blockers".
'''
open('12-sources.md','w',encoding='utf-8').write(T)
