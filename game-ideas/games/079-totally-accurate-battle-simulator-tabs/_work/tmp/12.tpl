# Totally Accurate Battle Simulator (TABS): sources

All read between 25 and 30 December 2026. The network settings of this computer refused every outside website, so the manual rests on material that a collector had saved from Steam on 25 December 2026, and on search titles.

## Pages used

| Address | Read on | What came from it |
|---|---|---|
| https://store.steampowered.com/app/508440/ | 2026-12-25 | price, dates, languages, requirements, store text, 8 pictures, reviews per month |
| https://steamcommunity.com/app/508440 | 2026-12-25 | 1,601 players in the game |
| https://steamcommunity.com/achievements/508440 | 2026-12-25 | 64 achievements, 26 of them with text and share |
| https://store.steampowered.com/news/app/508440 (saved as `_work/steam/news.md`) | 2026-12-25 | 110 posts and patch notes, January 2018 to July 2026, all read; long ones were shortened by the collector |
| https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ (app 508440) | 2026-12-25 | 1,000 bad and 998 good reviews |
| https://steamcommunity.com/sharedfiles/filedetails/ (51 single addresses) | 2026-12-25 | players' pictures; each address stands in `images/index.md` |

## How the reviews were read and counted

- The sample: from ten equal periods between the first review and today, the most helpful of each. Bad reviews are half of the sample but only 2% of all.
- All 1,998 were read whole: thirteen portions, then the 477 cut-off ends from the raw file.
- Two ways of counting were used, and 08 and 09 say which:
  1. **By words.** The reviews that contain at least one word of a list. Fourteen hits were drawn by chance and read, to see how many mean it.
  2. **By reading.** Hits of a list, and reviews noted while reading, were read one by one. Their numbers stand below.
- One reader did this, so borders between two points are a matter of judgement.

## Reviews counted by reading

| Point | Count | Bad reviews (N) |
|---|---|---|
@@HAND@@
Refunded (09-4): 76 bad reviews carry this mark in the saved data (`refunded`).

## Word lists of the counts by words

Patterns for Python's `re` with IGNORECASE, over the field `text` in `_work/reviews/raw.jsonl`. [P] means the number of good reviews (998) is used in the manual, [N] that of the bad ones (1,000).

```
@@WORDS@@```

## Seen only as search results, page not opened

Ten searches on 30 December 2026. Only titles and addresses were seen; the few facts taken from a title are marked in the text.

| Page | What the title says |
|---|---|
| metacritic.com, pages for PC, PS4, PS5, Switch, Xbox | game pages; no score in the title |
| opencritic.com/game/14619 | game page; no score in the title |
| mobygames.com/game/138718 | game page |
| en.wikipedia.org | article on the game |
| bit-tech.net | a preview and a review |
| pcgamer.com | the game leaves early access and gets multiplayer |
| pcgamesn.com | date of version 1.0 |
| wccftech.com | hands-on preview |
| boingboing.net/2019/12/30/totally-accurate-battle-simula.html | post on the game |
| tabs.wiki.gg, pages Faction, Medieval, Tribal, Farmer, Legacy, Wild West, Secret, Cut Content and others | player wiki |
| fandom, tvtropes | player wikis |
| gameskeys.net, mejoress.com, gameranx.com | guides: "How to Unlock All 27 Secret Units in TABS", "How to Unlock Legacy Campaign (16 Secret Units)" |
| magicgameworld.com | keyboard controls |
| familygamingdatabase.com | page on the game |
| gamedeveloper.com (three pages), gamesbeat, gamesindustryafrica | talks with the makers |
| landfall.se/tabs-press-kit | press kit |
| karlflodin.bandcamp.com, befreed.ai | "Processing Victory Algorithm (Simulation Placement)"; Karl Flodin and the sound of TABS |
| apps.apple.com id6743115658, pocketgamer.com, gamingonphone, droidgamers, taptap.io | the Pocket Edition |
| ranker.com, alternativeto.net, rawg.io, premiumcdkeys.com, likethisgame.com, nodal.gg, reviewgeek.com | lists of similar games |

## Refused or missing

- Every outside website: refused by the network settings here. So no press review, no score, no wiki and no roadmap of the makers could be read.
- Not found in the saved material: team size, age rating, sales, full unit list with prices and values, names of the levels in order, 38 achievements, controller buttons, keys for up and down, pictures of the Evil map, the main menu and the campaign list.

## How sure the parts are

| Part | How sure |
|---|---|
| Dates, features, patches | high: makers' own posts |
| Numbers of units, maps, hidden units | middle: counted by players, who differ by a few |
| Prices of units | low: single notes from different years |
| Group of a unit marked with a star in 02 | guess |
