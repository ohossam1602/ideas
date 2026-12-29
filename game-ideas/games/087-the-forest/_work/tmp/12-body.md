# The Forest: sources

All dates are days of reading. Nothing in this manual comes from memory: each statement goes back to one of the opened sources, or is marked as a guess, a reading, or a title seen in a search.

## Opened and used

| Source | Address | Read | What came from it |
|---|---|---|---|
| Steam store page | https://store.steampowered.com/app/242760/ | 2026-12-25 | facts, price, languages, system needs, content note, store text, Metacritic figure |
| The makers' posts on Steam, 235 of them, 2014 to 2025 | https://store.steampowered.com/news/app/242760/ | 2026-12-25, all of the saved text read 2026-12-29 | versions, dates, rules, recipes, items, modes; cited as "(news, date)" |
| Steam achievements | https://steamcommunity.com/achievements/242760 | 2026-12-25 | 26 of 45 names with shares; the saved page ends there |
| Steam reviews | https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ | 2026-12-25 | totals 659,084 positive and 30,920 negative; the sample of 1,987, cited as N1 to N1000 and P1 to P987 |
| Steam review history | https://store.steampowered.com/app/242760/ (graph of the page) | 2026-12-25 | shares by month in 00 and 09 |
| Store pictures, 16 | same store page; the address of each picture is in `images/index.md` | 2026-12-25 | 04, 07, `images/` |

A single review can be found by its number in `_work/reviews/raw.jsonl` (field `n`).

## Seen only as search results, page not opened

The network here refuses all outside pages. Ten searches were made on 2026-12-29; they return titles and addresses only. Nothing but the title was used.

| Search | Addresses | What the title says, and its use |
|---|---|---|
| 1 General | wikiwand.com/en/The_Forest_(video_game); giantbomb.com/the-forest/3030-7675/; playstation.com/en-us/games/the-forest/; tvtropes.org/pmwiki/pmwiki.php/VideoGame/TheForest; gamepressure.com/games/the-forest/z636e8; gameinformer.com/product/the-forest | name of the game only; not used |
| 2 Press reviews | gameinformer.com/games/the_forest/b/pc/archive/2018/05/14/a-gruesome-champion.aspx; destructoid.com/reviews/review-the-forest/; gamespot.com/reviews/the-forest-review/1900-6416922/; opencritic.com/game/6029/the-forest/reviews | "a gruesome champion"; "I'm wearing her clothes!"; used in 08 |
| 3 Makers and sales | gamingbolt.com/the-forest-has-now-sold-over-5-million-copies; videogamer.com/news/the-forest-has-moved-53-million-copies; gamedeveloper.com/console/horror-survival-game-i-the-forest-i-has-sold-over-5-3-million-copies; gamedeveloper.com/design/fine-young-cannibals-developing-early-access-hit-i-the-forest-i-; gameskinny.com/culture/interview-endlight-games-ben-falcone-talks-to-gameskinny-about-the-forest/; gamesradar.com/how-endnight-games-levelled-up-sons-of-the-forests-island; magzter.com/en/stories/puzzle-gaming/Edge-UK/ENDNIGHT-GAMES | "The Forest has moved 5.3 million copies"; used in 00 |
| 4 Saves | twinfinite.net/guides/forest-save-game-file-location/; steamdb.info/app/242760/ufs | not used |
| 5 Age rating | esrb.org/ratings/10034942/the-forest/ | a rating page exists, the letter is not in the title |
| 6 Review marks | legacy.prod.metacritic.com/game/pc/the-forest-2014/critic-reviews; legacy.prod.metacritic.com/game/playstation-4/the-forest/critic-reviews; opencritic.com/game/6029/the-forest | not used |
| 7 Music | rawg.io/creators/gabe-castro; mobygames.com/company/22108/endnight-games-ltd/; tunefind.com/game/the-forest-2018; gabecastro.bandcamp.com/community; pcgamer.com/au/the-forest-early-look-scavenging-and-survival-in-a-land-of-clever-cannibals | the name searched for appears, but no title says that this person wrote the music; so "not found" in 06 |
| 8 Caves | exputer.com/guides/the-forest-cave-locations/; pindrop.gg/the-forest/caves; pindrop.gg/the-forest/key-items; pindrop.gg/the-forest/guides/weapons-and-gear-locations; zap-hosting.com/en/tools/the-forest/map?cat=item; gamevoyagers.com/the-forest-all-cave-locations-item-guide | maps exist; good places to check 02 from another computer |
| 9 Third game | gematsu.com/2025/12/forest-3-announced; gamingbolt.com/forest-3-announced-by-endnight-games-apparently-set-on-an-alien-world; gamesradar.com/games/forest-3-guide; vgchartz.com/article/466556/endnight-games-announces-forest-3/ | "Forest 3 Announced by Endnight Games, Apparently Set on An Alien World"; used in 00 |
| 10 Ending | escapistmagazine.com/what-happened-at-the-end-of-the-forest/; looper.com/354226/the-forest-ending-explained/; thecinemaholic.com/the-forest-ending | not used; the endings in 05 rest on players' accounts |

## Named by the makers, not opened

The long change lists stop on Steam after a few hundred lines and point to http://survivetheforest.com and to posts at facebook.com/SKSgames. Neither could be opened. So items and recipes that stood only there are missing in 02.

## How the reviews were read

- The sample: 1,000 negative and 987 positive reviews in all languages, drawn from ten periods from 2014 to 2026. It holds as many negative as positive ones on purpose; it does not show how common a view is among all players.
- All 18 portions were read, 1,987 reviews. In 1,095 of them the end was cut off there. Of these, 945 remainders were read whole from the raw file (474 negative, 471 positive). 150 were left out: remainders under 90 characters, rating forms, exact copies (P442 and P520 repeat P207), a crash log (N352), and pasted cooking recipes or jokes (N169, P608, P726, P867).
- Reviews not in English were read in the original; short quotes from them are marked "(translated)".
- "How often" figures come from the script `_work/tmp/count.py`: it counts the reviews that hold at least one pattern of a list, over the whole text. To repeat it: `/usr/bin/python3 -I _work/tmp/count.py`; with a name and a number (`count.py D05 20`) it prints that many hits drawn with a fixed seed.
- Up to 20 hits of each list were then read, and the column "Meant it" says how many truly spoke of the matter in that sense. A count is therefore an upper figure of those the list finds, while other wordings are missed.

## Word lists

The full patterns with all languages follow below the table.

| List | Subject | Counted in | Hits | Meant it | Main English words |
|---|---|---|---|---|---|
@@ROWS@@

Shares by year (09-1, 09-2, 09-8, 09-17) use the same lists, split by the date of the review. Hours in 00 and 09 are the hours at the time of writing, as Steam gives them.

### Full patterns

```
@@PATS@@
```

### Names of other games (figures in 10)

Two patterns also catch other things, which were taken out by reading: Stranded Deep 8 hits, 5 meant the game; Raft 11 hits, 5 meant the game, and one more review (P733) names it without a space before it.

```
@@NAMES@@
```

## Where sources disagree

| Matter | Accounts | What the manual does |
|---|---|---|
| Day of the worm | "past day 20" (P477), about 30 (P598), 40 (N291) | gives all three |
| Number of cannibals' attacks | constant for many (N138, N875); one saw none for over 20 days (N275) | explains by place, size of base and version (guess) |
| Size of the team | 4 at the start (P773, P949, N276); 2, later 15 to 17 (P107) | gives both |
| Whether effigies help | they frighten (news); they draw (N635, N786) | gives both |
| Boss | under a minute (P975); 30 tries (P432) | gives both |
| Last scene of the shooting ending | before 2018 the boy turned into a monster (P337, P207); altered in January 2018 (P276) | describes both versions |
| How the sparing ending looks | the photo is burnt (P339, P362, P425) or torn (P335); P949 lets the mutants vanish | first version told, second named, third left out because it stands alone |
| Where the artifact lies | on the yacht (P339); a key there, the thing in the mountain (P326); empty cabin (N722) | gives all three |
| Whether cannibals swim | no (news, N950); an old version: yes (P318) | says so |

One long review, P949, reads as if written by a machine. Its figures on money and sales are given only as its own.

## Not found

| Matter | Looked where |
|---|---|
| Age rating | store page, search 5 |
| Length of a day in minutes | reviews and posts, "minutes" near "day" and "night" |
| 19 of 45 achievements with shares; 15 of them without any name | achievements page (cut), reviews |
| Which number belongs to which cave | reviews, posts |
| Costs of most buildings; amounts for the warm suit, bone arrows, spear bag | reviews, posts |
| Full list of gamepad buttons; the crouch key | reviews, posts, store page |
| Composer of the music | reviews, posts, search 7 |
| Text of any press review | search 2 and 6 |
| Official names of most caves, of the doctor's first name beyond players' accounts | reviews |
| More than 16 pictures | only the store pictures were saved; see `images/index.md` |
