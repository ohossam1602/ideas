# Supermarket Simulator: Sources

Every page used for this manual. **All pages were read on 25 December 2026** (local time) with the shared tool, one request at a time, unless the table says otherwise. The whole text of each page is kept in `_work/pages/`. Pictures have their own list with addresses in `images/index.md`.

**How sure is something?** Three grades are used in the files:

- **sure:** seen in a picture of the game, in the patch notes, in the shop page, or named by two independent sources;
- **single source:** the source stands right behind the statement;
- **guess** or **own calculation:** marked with these words.

## 1. Which game this is

Supermarket Simulator by Nokta Games, Steam number 2670630, https://store.steampowered.com/app/2670630/. Not to be mixed up with: "Supermarket Together", "Hypermarket Simulator", "Megastore Simulator", "Market Simulator" by another studio (2026), Roblox games of the same name, and the copy on Google Play (see part 8).

## 2. Steam: facts, news, reviews

| Page | What came from it |
|---|---|
| https://store.steampowered.com/app/2670630/ and `?cc=us` | price, languages, needs of the computer, share of good reviews, description, bundles (`_work/steam/store.md`) |
| https://store.steampowered.com/app/2772560/?cc=us | free first version "Prologue": the dropped story with the gangs |
| https://store.steampowered.com/dlc/2670630/?cc=us | US prices of the seven packs |
| https://store.steampowered.com/app/4078560/ (Electronics), /4078570/ (Hardware), /4196060/ (Bakery), /4196070/ (Ice Cream), /4196080/ (Everyday Essentials), /4199610/ (Vending Machine), /4053820/ (Clothing) | content, date and share of good reviews of each pack |
| Steam news interface (89 posts, 2023-11-03 to 2026-12-22, `_work/steam/news.md`) and https://store.steampowered.com/events/ajaxgetpartnereventspageable/ | every update, bug repair, apology, date; many pictures |
| Steam achievements (`_work/steam/achievements.md`) | 15 achievements with share of players |
| Steam review histogram (`_work/steam/review-history.tsv`) | mood by month |
| Steam reviews (`_work/reviews/`, collected from Valve's own review interface) | **2,096 usable reviews, all read: 1,098 bad, 998 good**, in more than twenty languages, spread over ten equal periods from February 2024 to December 2026; with them came the maker's public answers (used: the answer to N641) |
| https://steamcommunity.com/sharedfiles/filedetails/?id=3671962454 | a player's guide on Steam (April 2026, version 1.2.7): all 294 goods with licence, pieces per box and per shelf place, profit per piece when ordered and when fetched (the buying and market prices in 02 are calculated from these), town shops, bakery and ice cream |
| https://steamcommunity.com/sharedfiles/filedetails/?id=3406587565 | a player's guide on Steam, "Tips & Tricks" (posted 14 January 2025; updated "1 Jan", shown without a year as Steam does for the current year, so 2026; begun for version 0.6, with later lines on 0.8 and 1.1.7): self-checkout 900 $, delivery fees and the limit of 50, extra price of coloured furniture, restocker habits, thieves, dirt, paint buckets, total cost of the shop |
| Steam forum posts, seen only as extracts of a web search | price of the scooter, boxes in the car, a second mention of the self-checkout price |

Codes: **N1 to N1098** are the bad reviews, **P1 to P998** the good ones (two of the 1,000 collected had no usable text). The numbers are the same as in `_work/reviews/raw.jsonl`. Names of reviewers were never stored. The counts in 08 and 09 are our own rough counts; one review can count several times. The sample holds the most helpful reviews of each period, so it shows what moved people, not the exact share of all buyers.

## 3. Other shops

| Page | What came from it |
|---|---|
| https://www.xbox.com/en-US/games/store/supermarket-simulator/9NR0GCBSLDW4 | price, ESRB rating, publisher Naisu, release 8 October 2025, functions |
| https://www.xbox.com/en-US/games/store/supermarket-simulator-dlc-bundle/9N4F2G1W0CQJ/0010 | pack bundle |
| https://store.playstation.com/concept/10017849 | 3.91 of 5 from 620 ratings, price, release 12 November 2026, comfort functions |
| https://supermarketsimulator.com/ | the studio's own history since 2017 |
| https://play.google.com/store/apps/details?id=com.nokope.supermarket.simulator | the copy on Android (not by Nokta Games): number of downloads, wishes of phone players |
| https://www.taptap.io/app/33631310 | no official phone version; people wait for it |

## 4. Press and news

| Page | What came from it |
|---|---|
| https://gameworldobserver.com/2024/03/05/supermarket-simulator-viral-success-40k-ccu-turkish-devs | studio (founded in 2017, phone games before), team of four, 33,000 wish lists, Twitch numbers, first price |
| https://www.gamespress.com/Supermarket-Simulator-Exits-Early-Access-and-Launches-V10-on-PC | full version, one developer who had been laid off |
| https://www.gamespress.com/SUPERMARKET-SIMULATOR-PHENOMENON-SETS-DIGITAL-12-NOVEMBER-LAUNCH-DATE- | PS5 and Switch 2, boxed editions |
| https://www.invenglobal.com/articles/28543/supermarket-simulator-launches-on-ps5-and-nintendo-switch-2-physical-edition-due-december-4th | the same, prices |
| https://www.notebookcheck.net/65-000-reviews-even-before-official-launch-New-management-sim-hits-Steam-with-a-25-launch-discount-and-future-multiplayer-plans.1040173.0.html | launch discount, four-month project |
| https://www.donanimhaber.com/supermarket-simulator-satis-rekorlari-kiriyor--184617 | "3 million sold" (2024-11-26, Turkish) |
| https://automaton-media.com/articles/newsjp/20231102-270566/ | first announcement as "Market Simulator", mafia loan (Japanese) |
| https://automaton-media.com/articles/newsjp/20240315-286115/ | discussion about the machine-made cover (Japanese) |
| https://www.gamepressure.com/newsroom/steam-early-access-star-under-barrage-of-player-accusations-ai-wa/z36ad8 | the same discussion |
| https://www.creativebloq.com/3d/video-game-design/how-should-game-developers-respond-to-ai-art-accusations | the same discussion |
| https://gamepressure.com/games/supermarket-simulator/z1691a and https://gamepressure.com/newsroom/supermarket-simulator-multiplayer-and-coop-explained/z669eb | summary of players' wishes; co-op not planned in 2024 |
| https://www.gamesradar.com/my-very-patient-customers-were-obsessed-with-cooking-oil-in-this-chill-supermarket-management-steam-next-fest-demo | demo of February 2024 |
| https://ixbt.games/news/2025/06/21/vysla-polnaya-versiya-tureckogo-xita-s-93-polozitelnyx-otzyvov-v-steam.html | full version (Russian) |
| https://games.mxdwn.com/?p=186322 | ten large updates in early access |
| https://www.famitsu.com/article/202506/45336 and https://www.famitsu.com/article/202602/66799 | a day explained step by step, first result page (Japanese) |
| https://www.thexboxhub.com/the-viral-pc-hit-is-on-xbox-as-supermarket-simulator-stocks-up-with-a-day-one-game-pass-launch/ | start on Xbox |

## 5. Reviews by the press

| Page | Score |
|---|---|
| https://sirusgaming.com/supermarket-simulator-review/ | 9 / 10 |
| https://3rd-strike.com/supermarket-simulator-review | 8.4 / 10 |
| https://www.thexboxhub.com/supermarket-simulator-review/ | 4 / 5 |
| https://completexbox.co.uk/reviews/supermarket-simulator-review/ | 75 % |
| https://www.gamespew.com/2025/11/supermarket-simulator-review/ | 7 / 10 |
| https://www.thumbculture.co.uk/supermarket-simulator-pc-review | Gold award |
| https://a-to-jconnections.com/gaming/game-review-supermarket-simulator | no score, recommended; many good pictures |
| https://www.nindiespotlight.com/game_profile.cfm?game=supermarket-simulator-switch-2 | 5.8 / 10 (Switch 2) |
| https://opencritic.com/game/18883/supermarket-simulator/reviews?page=1 | list of the scores (one entry there belongs to another game and was left out) |

## 6. Guides and tables

| Page | What came from it |
|---|---|
| https://bloxodes.com/wiki/supermarket-simulator (with /licenses, /products and two more product pages) | 186 goods, 29 licences; agrees with the Steam guide |
| https://theguidehall.com/supermarket-simulator-how-unlock-storage/ | prices of all 15 storage sections, pictures |
| https://theguidehall.com/supermarket-simulator-how-get-more-customers/, /stock-shelves-supermarket-simulator-co-op/, /supermarket-simulator-how-move-items/, /supermarket-simulator-guides-hub/ | points, co-op, moving goods |
| https://commonsensegamer.com/?p=36276 | conditions for the first four cashiers |
| https://gamerblurb.com/articles/how-to-make-more-money-in-supermarket-simulator, /supermarket-simulator-online-orders-guide, /how-to-get-more-customers-in-supermarket-simulator | online orders, prices, guests |
| https://gamerant.com/supermarket-simulator-best-ways-to-optimize-your-store/ and /supermarket-simulator-beginner-tips-mistakes-avoid/ | habits of good players |
| https://gameplay.tips/guides/supermarket-simulator-product-licenses-guide-with-tips-and-tricks.html, -financials-guide.html, -guide-to-storage-room-organization-and-purchasing.html, -how-to-cope-with-large-amount-of-stock.html, -how-to-cheat.html | early prices, shipping cost, storage, save file |
| https://www.gameleap.com/articles/ (loans, restocking, prices, restocker bug, beginner's guide, update of 29 March) | loans, first orders, early screens |
| https://gamesfuze.com/?p=50900 | loans |
| https://www.thegamer.com/supermarket-simulator-unlock-storage-guide/ | first storage |
| https://www.pcgamingwiki.com/wiki/Supermarket_Simulator | field of view, mouse settings (short page) |

## 7. Numbers and rivals

| Page | What came from it |
|---|---|
| https://steamcharts.com/app/2670630 | players by month |
| https://steamspy.com/dev/Nokta+Games | estimate of owners |
| https://store.steampowered.com/app/ 2709570, 3819640, 3614460, 3070070, 3552140, 2274620, 2723430, 968250, 1331550, 1149620, 1415660, 5164770 (each with `?cc=us`), https://store.steampowered.com/bundle/71574/RRRRetro/?cc=us | rivals in file 10 |
| https://vaporlens.app/app/ 2670630, 2709570, 3819640, 3070070, 2274620, 1331550, 2723430, 3552140 | machine-made summaries of players' opinions; used only as "players say" |

## 8. Seen but not used, with the reason

| Page | Reason |
|---|---|
| https://smsimhub.com/ and two guides | written by a machine, wrong in many points (tobacco licence, rain, 2,000 $ start money) |
| https://www.cheats.co/game/supermarket-simulator | invented objects |
| https://finalboss.io/supermarket-simulator-1-0-launches-on-steam-a | advertising tone, some claims without proof |
| https://xboxplay.games/ (loans, restocker) | only headings |
| https://noktagames.com | page under maintenance |
| Complete Xbox on "wages and schedules" | not in the game at that date; left out |
| Pages about Roblox or phone games of the same name | other games |

## 9. Refused or missing

| Address | Answer |
|---|---|
| metacritic.com, trueachievements.com, steamdb.info, nexusmods.com, supermarket-simulator.fandom.com | refuse programs; not gone round. For the Fandom wiki (staff, sections of the shop, loans), TrueAchievements (sections) and SteamDB (engine) only the short extracts shown by the normal web search were used; this is said where they are used |
| casualgameguides.com, gameplay.tips search, Google Play search, api.steampowered.com news | not allowed or too many requests |
| gamenguides.com (loans), earlyguides.com, gameleap.com (one old address), en.wikipedia.org/wiki/Supermarket_Simulator, official game on Google Play | do not exist |
| vaporlens.app pages for 968250, 1149620, 3614460 | do not exist |
| steamcommunity.com | allowed only few pages, then long pauses; two guides read |
| dotesports.com | refused programs (403); not gone round |
| destructoid.com; primagames.com (where a pcinvasion.com address leads) | refused programs (403); page not found (404), 2026-12-25; both tried for how to take wrong change back |

## 10. What could not be found

- Which key or click takes wrongly given change back, and whether there is a shout for it: patch notes, saved guides, PCGamingWiki's pictures and one web search (2026-12-25); the Steam discussions that search listed were not read (our limit there was used).
- The names of the three achievements of early access and the day on which each of the other twelve was added: worked out from reviews and the patch note of 1 May 2025. The list of dates would be at https://steamcommunity.com/stats/2670630/achievements/ (could not be opened on 2026-12-26).
- Exact prices of some shop sections (13, 14, 16, 17, 19, 21, 22 and the new ones after 23): only sums are known (`03`).
- Prices of the skateboard, bicycle, car and pickup; wage of the courier and of the customer helper.
- The exact formula for the number of guests a day and for the points per level; the levels which the floor sections after the 23rd need.
- When exactly a bankrupt shop gets the rescue loan and when it is lost (patch notes, reviews, saved guides).
- Whether the town shops have ever needed a level or a licence, and how the game hands out the figures in co-op (patch notes, reviews, saved guides).
- Today's number of people in the studio; official sales numbers.
- Sharp pictures of the town map, the vehicle page, the growth page and the oven. Older news pictures of these are smaller than 600 pixels and were refused.
- A long interview in writing with the developer. There is one spoken podcast in Turkish ("Developer Sessions", episode 4), found by search, not heard.
- Nobody of us played the game. Everything about feeling comes from pictures, patch notes and players.
