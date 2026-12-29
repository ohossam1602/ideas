# The Long Dark: Sources

## How this was read

- **Steam's own data** (store page, 375 news posts, achievements, reviews) were collected on 25 December 2026 and lie in `_work/steam/` and `_work/reviews/`. Long posts were cut there at about 3,500 characters; the most important change lists since December 2022 were therefore read again whole on SteamDB (below).
- **Players:** 1,994 Steam reviews with text (996 positive, 998 negative), all read in full and coded by one reader on 29 December 2026; how, stands at the head of 08. Counts with review numbers: `_work/counts.md`. A fact that only players name carries their number in the text.
- **Web pages** were read on 29 December 2026 with a reading tool that gives back what a small language model wrote from the page, not the page itself; some were stored copies of earlier weeks. So only passages that came back as word-for-word quotes stand in quotation marks, and numbers were compared across sources where a second one exists. What each page gave is kept in `_work/pages/`.
- **The two wikis with most of the numbers** (Korean *namu*, Japanese *jp*) are measurements by players, read in machine translation. The studio publishes hardly any numbers.
- **Nobody of us played the game** for this manual. What stands here on look rests on 72 pictures, on sound on what makers and players write.
- **Pictures:** from the Steam store and from players' public screenshots on Steam; the address of each stands in `images/index.md`. No new pictures could be fetched in this sitting.
- Short names in the text: *news*, *jp*, *namu*, *blox* (bloxodes.com), *GIN* (gameindustry.com), *cmf* (cmf-fmc.ca), *N…* and *P…* for negative and positive reviews.

## Steam

| Address | Read | What came from it |
|---|---|---|
| https://store.steampowered.com/app/305620/ | 2026-12-25 | Facts, price, languages, requirements, number of reviews, store pictures |
| https://store.steampowered.com/news/app/305620/ | 2026-12-25 | 375 posts from 2014 to 16 December 2026: dates, changes, plans (*news* in all files) |
| https://steamcommunity.com/achievements/305620 | 2026-12-25 | 26 of the 87 achievements with shares of owners |
| https://steamcommunity.com/app/305620 | 2026-12-25 | Players at that moment, screenshots |
| https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ | 2026-12-25 | 2,000 reviews from ten equal periods |
| https://www.exophase.com/game/the-long-dark-steam/achievements/ | 2026-12-29 | All 87 achievements with aims, shares of the players it follows (02, 03, 09, 11) |

**The studio's change lists, whole, as SteamDB keeps them** (read 29 December 2026; cited in the text as *news* with the date):

| Address | Version, date | What came from it |
|---|---|---|
| https://steamdb.info/patchnotes/4477037 | 1.64, 10 December 2019 | Timberwolves, feats; nothing on wolves and fire (01) |
| https://steamdb.info/patchnotes/4588650 | 1.71, 20 January 2020 | No repairing in the dark (01) |
| https://steamdb.info/patchnotes/10143117 | 14 December 2022 | Finds spread anew, rifles rarer, does (02) |
| https://steamdb.info/patchnotes/10888573 | 30 March 2023 | Bunkers, acorns, beach finds |
| https://steamdb.info/patchnotes/11507796 | 2.17, 21 June 2023 | Fishing, recipes |
| https://steamdb.info/patchnotes/11583302 | 2.19, 28 June 2023 | Decay of oil, salt, flour |
| https://steamdb.info/patchnotes/11699494 | 2.21, 14 July 2023 | No rule changed |
| https://steamdb.info/patchnotes/12243327 | 2.23, 26 September 2023 | Wolves and fires, drinking from the pot (01) |
| https://steamdb.info/patchnotes/13221996 | 2.27, 24 January 2024 | Rabbits and ptarmigan by bare hand, scurvy as a setting (01) |
| https://steamdb.info/patchnotes/14750005 | 2.28, 24 June 2024 | Misery, Cheat Death, key G (01, 07) |
| https://steamdb.info/patchnotes/14925473 | 2.31, 4 July 2024 | Misery's last stage |
| https://steamdb.info/patchnotes/15191629 | 2.32, 7 August 2024 | Cheat Death |
| https://steamdb.info/patchnotes/16548171 | 2.33, 2 December 2024 | Animals' places set anew, cougar (01) |
| https://steamdb.info/patchnotes/16740202 | 2.36, 16 December 2024 | Timberwolves fewer, cheaper swaps (01, 02) |
| https://steamdb.info/patchnotes/17697183 | 2.40, 19 March 2025 | Weak ice and carcasses, pemmican (01, 02) |
| https://steamdb.info/patchnotes/18590607 | 2.42, 27 May 2025 | Meat and tins last longer, ruined food, swaps (01, 02) |
| https://steamdb.info/patchnotes/18774559 | 2.44, 10 June 2025 | Lost sledges |

## Web pages

129 addresses, all read on 29 December 2026. The number in brackets is the file they serve.

### Official pages of the studio

| Address | What came from it |
|---|---|
| https://www.thelongdark.com/?p=3842 | Page of WINTERMUTE: the five episodes in the studio's words (05) |
| https://thelongdark.com/expansion/ | Contents of the six parts of *Tales from the Far Territory* (02, 03) |
| https://www.thelongdark.com/news/dev-diary-october-2024/ | Plans for Episode Five (05) |
| https://www.thelongdark.com/news/dev-diary-march-2026/ | Length and shape of Episode Five (02, 05) |
| https://thelongdark.com/?p=4702 | Part Five of *Tales*: two feats (02) |
| https://www.thelongdark.com/?p=4769 | Part Six: the cougar of today, trader, animals (01) |
| https://www.thelongdark.com/?p=4737 | Diary of October 2024, second address: cougar and trader can be left out (01) |
| https://www.thelongdark.com/news/dev-diary-december-2026/ | Diary of December 2026: plans for 2027, season pass, Iron Road (03, 09, 10) |
| https://www.thelongdark.com/?p=4956 | Diary of August 2026: prices, what comes after the story (09) |
| https://www.thelongdark.com/?p=1194 | Post *Rugged Sentinel*, quartering a deer in 60 minutes (01) |
| https://hinterland.com/creations/music-for-the-long-dark-volume-one | Pieces and length of the first album (06) |
| https://hinterlandforums.com/forums/topic/15599-wolf-stalking-from-100-150-yards-away-new-scent-mechanic | Players on smell and distance of wolves, June 2017 (01) |
| https://hinterlandforums.com/forums/topic/8329-unrealistic-rest-caloric-requirements/ | Players on calories at rest, December 2015 (01) |

### Wikis, tables and guides

| Address | What came from it |
|---|---|
| https://en.namu.wiki/w/더%20롱%20다크 | Korean wiki, main page: regions, platforms, requirements |
| https://en.namu.wiki/w/더%20롱%20다크/동물 | Animals: yields, bleeding times, cougar (01, 02) |
| https://en.namu.wiki/w/더%20롱%20다크/도전%20모드 | Challenges (02) |
| https://en.namu.wiki/w/더%20롱%20다크/수집품 | Collectibles (02) |
| https://en.namu.wiki/w/더%20롱%20다크/난이도와%20공략 | Levels, cold with time, wear (01) |
| https://en.namu.wiki/w/더%20롱%20다크/시설%20및%20가구 | Beds, fires, storage, benches (01, 02) |
| https://en.namu.wiki/w/더%20롱%20다크/아이템 | Things (02) |
| https://en.namu.wiki/w/더%20롱%20다크/상인 | Trader: trust and all swaps (02) |
| https://en.namu.wiki/w/더%20롱%20다크/상태%20이상 | Needs, Condition, afflictions (01) |
| https://wikiwiki.jp/tld-jp/Tips | Japanese wiki: clock, saving (01); read together with its page FAQ |
| https://wikiwiki.jp/tld-jp/FAQ | What comes back, saving (01) |
| https://wikiwiki.jp/tld-jp/初心者ガイド | Beginner's page: signs, needs, cooking (01, 07) |
| https://wikiwiki.jp/tld-jp/さらなるヒント | Load, smell, wind, sign for shelter (01, 07) |
| https://wikiwiki.jp/tld-jp/難易度 | The five levels in numbers (01) |
| https://wikiwiki.jp/tld-jp/病気・怪我 | Afflictions, Cheat Death (01) |
| https://wikiwiki.jp/tld-jp/着火剤 | Fire: chances, fuel (01) |
| https://wikiwiki.jp/tld-jp/狩猟 | Hunting (01) |
| https://wikiwiki.jp/tld-jp/スキル | Skills (02) |
| https://wikiwiki.jp/tld-jp/クラフト | Where things are made, curing times (02) |
| https://wikiwiki.jp/tld-jp/道具（アイテム） | Tools (01, 02) |
| https://wikiwiki.jp/tld-jp/飲み物と食べ物（アイテム） | Food, thirst, stimulants (01, 02) |
| https://wikiwiki.jp/tld-jp/侵入者攻略 | Interloper: the hard first days (01, 03) |
| https://wikiwiki.jp/tld-jp/チャレンジ | Challenges with hardness (02) |
| https://wikiwiki.jp/tld-jp/実績 | Achievements (02) |
| https://wikiwiki.jp/tld-jp/Tales%20from%20the%20Far%20Territory | The three tales, cougar (01, 02, 05) |
| https://wikiwiki.jp/tld-jp/EP1 | Episode One, tasks and story (02, 05) |
| https://wikiwiki.jp/tld-jp/EP2 | Episode Two |
| https://wikiwiki.jp/tld-jp/EP3 | Episode Three |
| https://wikiwiki.jp/tld-jp/EP4 | Episode Four |
| https://wikiwiki.jp/tld-jp/EP5 | Episode Five; read three times, for tasks, story and names |
| https://bloxodes.com/wiki/the-long-dark/regions | Regions and their neighbours (02) |
| https://bloxodes.com/wiki/the-long-dark/clothing | Clothes, first half (02) |
| https://bloxodes.com/wiki/the-long-dark/clothing/page/2 | Clothes, second half (02) |
| https://bloxodes.com/wiki/the-long-dark/food-drink | Food and drink, with /page/2 (02) |
| https://bloxodes.com/wiki/the-long-dark/tools-weapons | Tools and weapons, with /page/2 (02) |
| https://bloxodes.com/wiki/the-long-dark/crafting-recipes | Recipes, with /page/2 (02) |
| https://bloxodes.com/wiki/the-long-dark/wildlife | Animals (01, 02) |
| https://www.pcgamingwiki.com/wiki/The_Long_Dark | Options, saves, key change, purchases (03, 07) |
| https://wikiwand.com/en/articles/The_Long_Dark | The Wikipedia article, state before Episode Five: people, sales, awards (00, 03) |
| https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/TheLongDark | Rules (01) and story (05); read twice |
| https://thegamerhq.com/2020/03/21/custom-settings-the-long-dark/ | Table of the own rules, March 2020 (01) |
| https://www.thegamer.com/the-long-dark-difference-feats-challenges/ | Feats and challenges (02) |
| https://magicgameworld.com/?p=8349 | Afflictions (01) |
| https://gameplay.tips/guides/5335-the-long-dark.html | Needs, light, rules in numbers (01) |
| https://gameaccess.info/controls-walkthroughthe-long-dark/ | Pad controls (07) |
| https://www.yekbot.com/the-long-dark-guide-for-an-average-survival/ | A player's guide of about 2018 (01, 02) |
| https://www.gametruth.com/guides/the-long-dark-trader-radio-deliveries/ | Trader's radios and days (02) |
| https://www.cheatbook.de/files/the-long-dark.htm | Needs in numbers; playing times of howlongtobeat (00, 01, 03) |
| https://vgtimes.ru/guides/109893-prohozhdenie-the-long-dark-epizody-1-5-vse-zagadki-klyuchi-i-tayniki.html | Russian guide to the episodes: keys, caches (02, 05) |
| https://landofgames.ru/articles/walkthroughs/3725-prohozhdenie-the-long-dark.html | Russian guide to the first version of Episodes One and Two (05) |
| https://truesteamachievements.com/a3018995/goods-and-services-achievement | How trust with the trader rises (02) |
| https://www.whisperofthehouse.com/the-long-dark-iron-road | Iron Road (02, 05) |
| https://www.whisperofthehouse.com/the-long-dark-iron-road/fulmar-boat | What the voyage to Cauldron Island uses up, at the start (02) |
| https://www.gamingdeputy.com/france/the-long-dark-iron-road-bateau-fulmar-fournitures/ | The same, and the way back (02) |
| https://www.theclick.gg/the-long-dark-iron-road-dlc/ | Iron Road (02, 05) |
| https://bloxodes.com/articles/the-long-dark-december-2026-update | Update of December 2026, plans for 2027 (02, 03) |
| https://bloxodes.com/articles/blackfrost-long-dark-2-first-gameplay-details | First film of the sequel in play (10) |

### Players outside the Steam reviews

| Address | What came from it |
|---|---|
| https://steamcommunity.com/app/305620/discussions/16/599638390296574878 | Thread on the second cougar, with answers of the studio, December 2024 (01) |
| https://steamcommunity.com/app/305620/discussions/4/599638172337498058 | Players on the cougar's first coming and on the settings at the start, December 2024 (01) |
| https://steamcommunity.com/app/305620/discussions/16/560232608049399932 | Thread on several cougars, December 2024 (01) |
| https://steamcommunity.com/app/305620/discussions/0/596262332765604267 | Thread on a bear that is not at its den, October 2026 (01) |
| https://steamcommunity.com/app/305620/discussions/16/599638390296650381 | Thread on the trader (02) |
| https://steamcommunity.com/app/305620/discussions/16/4633737175312177652 | Thread on Wyatt: brother, bunkers (05) |
| https://steamcommunity.com/app/305620/discussions/0/1636416951455360116 | Thread on starving on purpose, January 2019 (01) |
| https://steamcommunity.com/app/305620/discussions/0/2605804632888066036 | Thread on calories, August 2019 (01) |
| https://steamcommunity.com/app/305620/discussions/0/1741105805752578692 | Thread on own rules, April 2019 (01) |
| https://steamcommunity.com/app/305620/discussions/13/3200367934451793979 | Thread on the end of Episode Four (05) |
| https://www.dogdrip.net/360264254 | Korean diary of one player, Episode One (05) |
| https://www.dogdrip.net/368486210 | the same, Episode Three (05) |
| https://www.dogdrip.net/369158500 | the same, end of Two and begin of Four (05) |
| https://www.dogdrip.net/370657460 | the same, end of Four (05) |
| https://dtf.ru/games/5053161-final-the-long-dark-razacharovanie | A Russian player's article against Episode Five (05) |

### Press: reviews and scores

| Address | What came from it |
|---|---|
| https://www.pcgamer.com/the-long-dark-review/ | Review, 85 of 100 (06, 08, 09) |
| https://gameinformer.com/games/the_long_dark/b/playstation4/archive/2017/08/14/game-informer-review-the-long-dark | Review, 7.25 of 10 (08, 09) |
| https://gamespot.com/reviews/the-long-dark-review/1900-6416734/ | Review; score 6 of 10 taken from OpenCritic (04, 08, 09) |
| https://destructoid.com/?p=203905 | Review, 7.5 of 10 (06, 08, 09) |
| https://www.cubed3.com/games/reviews/nintendo-switch/the-long-dark | Review of the Switch version, 5 of 10 (04, 08, 09) |
| https://www.gameindustry.com/?p=173925 | Review of Episode Five, 4.5 of 5; its story (05, 08, 09) |
| https://ixbt.games/en/reviews/2026/05/05/dlia-tekh-kto-ustal-ot-beskonechnykh-vyzhivalok-obzor-the-long-dark-wintermute.html | Review of the whole story (05, 08, 09) |
| https://opencritic.com/game/4403/the-long-dark | Average 77, eight reviews (08, 09) |
| https://opencritic.com/game/4403/-/reviews?page=2 | Twenty more reviews with score and date (08, 09) |
| https://legacy.prod.metacritic.com/game/pc/the-long-dark/critic-reviews | Metascore 77, extracts (08, 09) |

### Press: talks, reports, making

| Address | What came from it |
|---|---|
| https://gameranx.com/features/id/17315/article/the-long-dark-interview-with-hinterland-games-raphael-van-lierop/ | Interview, 10 September 2013: team, look (04, 06) |
| https://gamedeveloper.com/business/inspiration-in-isolation-i-the-long-dark-i-takes-on-a-different-kind-of-survival-fiction | Report, 17 September 2013 |
| https://www.pcgamer.com/the-long-dark-a-new-post-disaster-survival-sim-launches-kickstarter-project | Report, 2013 (04) |
| https://www.dualshockers.com/dave-chan-on-audio-in-the-long-dark-it-exists-to-reinforce-all-other-aspects-of-the-game/ | The first audio director, 26 September 2013 (06) |
| https://www.pcgamer.com/the-long-dark-interview-with-raphael-van-lierop | Interview, October 2013 |
| https://www.pcgamer.com/the-long-darks-creative-director-explains-why-it-doesnt-need-zombies | Interview, 18 April 2014 (04) |
| https://www.gamesradar.com/hinterland-aims-reinvigorate-survival-genre-long-darks-painterly-canadian-wilderness | Edge, 16 March 2015: look and models (04) |
| https://www.pcgamer.com/creating-a-killer-wilderness-in-the-long-dark | Making of, 19 February 2016 (04, 06) |
| https://www.pcgamer.com/creating-a-killer-wilderness-in-the-long-dark/2 | its second page (04) |
| https://pcgamer.com/why-i-love-the-beautiful-isolation-of-the-long-dark | Essay, 18 May 2016 (04, 05) |
| https://www.vice.com/en/article/the-long-dark-is-a-video-game-where-the-main-character-is-the-wilderness | Report with the director's answers, 27 October 2017 (04, 06, 08) |
| https://www.npr.org/sections/alltechconsidered/2018/05/27/614097121/reading-the-game-the-long-dark | Essay, 27 May 2018 (05, 06, 08) |
| https://www.creativebloq.com/how-to/how-to-create-stylised-game-artwork | The studio's painting lesson, ImagineFX 157 (04) |
| https://blog.playstation.com/?p=217753 | The studio on Episode Three, 18 October 2019 (05) |
| https://kotaku.com/inside-the-long-dark-1840052958 | Report from the studio, 27 November 2019 (06) |
| https://www.pcgamer.com/the-long-darks-european-rating-has-been-raised-to-pegi-16-wont-affect-pc-players | Age rating in Europe, 28 July 2017 (00) |
| https://www.esrb.org/ratings/35633/the-long-dark/ | Age rating in North America (00) |
| https://pro.imdb.com/title/tt4016952 | Cast; stored copy of unknown date (06) |
| https://shacknews.com/article/142391/the-long-dark-raphael-van-lierop-interview-2024 | The director on cougar and trader, 30 November 2024 (01) |
| https://www.pcgamesn.com/the-long-dark/update-visuals | Picture options of May 2025 (04) |
| https://www.mobygames.com/game/82832/the-long-dark/credits/ | Credits of version 1.0 (04, 05, 06) |
| https://www.sonicmayhem.com/new-page-1-2 | The composer's own words (06) |
| https://www.gamerreverie.com/2021/01/soundtrack-saturday-long-dark.html | How single pieces sound (06) |
| https://cmf-fmc.ca/?p=69718 | Canada Media Fund on the Kickstarter (03) |

### Other games (10)

| Address | What came from it |
|---|---|
| https://handwiki.org/wiki/Software:Green_Hell_(video_game) | *Green Hell* |
| https://en.wikipedia.org/wiki/Subnautica | *Subnautica* |
| https://en.wikipedia.org/wiki/Kona_(video_game) | *Kona* |
| https://en.wikipedia.org/wiki/Don%27t_Starve | *Don't Starve*, rules |
| https://legacy.prod.metacritic.com/game/pc/dont-starve/critic-reviews | *Don't Starve*, critics |
| https://legacy.prod.metacritic.com/game/pc/frostpunk/critic-reviews | *Frostpunk*, critics |
| https://opencritic.com/game/6029/forest | *The Forest*, critics |
| https://opencritic.com/game/4368/impact-winter/reviews?order=asc | *Impact Winter*, critics |
| https://opencritic.com/game/16369/winter-survival/reviews | *Winter Survival*, critics |
| https://opencritic.com/game/19527/winter-burrow/reviews | *Winter Burrow*, critics |

## Refused, empty or left alone

| Address or site | What happened | What is missing because of it |
|---|---|---|
| https://aftermath.site/long-dark-wintermute-episode-5-review.md | Pay wall; only title, writer and date (10 April 2026) seen | A third critic on Episode Five |
| https://www.imdb.com/title/tt4016952/parentalguide/certificates | No rating entered; only a user's word for T | - (ESRB's own page was read) |
| https://www.imdb.com/title/tt8495446/fullcredits | Another game, nothing used | - |
| https://magicgameworld.com/?p=8556 (clothes) | Error | A second table of clothes |
| wikiwiki.jp, start page and page on the trader | Error | A second list of swaps beside namu |
| https://www.theclick.gg/?p=108827 (notes on version 2.60) | Error | The change list of 5 November 2026 whole; our copy is cut |
| nexusmods.com, page of a mod | Error | Details on mods, among them the one for several players |
| psnprofiles.com, guide 15353 | Error | A second list of achievements with aims |
| steamsolo.com, guide | Only a placeholder came back | - |
| pcgameshardware.de | Its rules bar programs | Not known what it held |
| invisibleculturejournal.com (from ivc.lib.rochester.edu) | The page that came back held no text on this game | An academic essay on the look of the land |
| Fandom wiki of the game, and a copy of it on another address | Known to refuse programs and on our list of sites not to open. Its robots.txt was opened once all the same; it bars our reader. No page of the wiki was read | Perhaps exact distances, calories by activity, life points, map details (guess) |
| IGN, Eurogamer, GOG, StrategyWiki, YouTube, neoseeker | Known to refuse programs, not opened | Their reviews; all films, so also the sequel's film of play and anything heard with one's own ears |

## Not found in any source we could read

- Calories burned by walking, sprinting, climbing, chopping; cooking times of today; how fast meat and tins spoil since May 2025; what the voyage to Cauldron Island costs since 8 December 2026; odds of the wolf fight; ranges of sight, hearing and smell in metres; life points of animals and harm of weapons; what "low" to "very high" of the own rules means in numbers.
- Size of the single regions; frame rates on Switch.
- Prices and dates of the season pass that the studio announced for 2027.
- Voices of Molly, Jace, Atwood and Donner; date and length of the second album.
- When and by what players die; a source for the layoffs that players claim.
- Pictures of many screens, animals and regions: the list stands at the end of `images/index.md`.

## Where sources differ

Both versions stand in the text itself, each with its source: price of 2017 and sum of the Kickstarter (03, section 6), average on OpenCritic (00), hunger by level (01, section 4), bearskin bedroll (01, section 5), time until hypothermia (01, section 6), heat of fir wood (01, section 8), painkillers and parasites (01, section 10), the cougar's days (01, section 12), dishes of the base game (02, section 9), Wyatt (05, section 9), the voice of Mathis (06, section 5).
