# The Witness: sources

## 1. What was read

| Source | Address | Read on | What came from it |
|---|---|---|---|
| Steam shop page | https://store.steampowered.com/app/210970/ | 2026-12-25 | Maker, date, price, languages, machines, Metacritic mark, number of achievements, shop text, pictures |
| Steam news, 16 posts | https://store.steampowered.com/news/app/210970 | 2026-12-25 | All updates 2016 to 2026 |
| Steam achievements | https://steamcommunity.com/achievements/210970 | 2026-12-25 | Endgame 18.8 %, one hidden |
| Steam review history | https://store.steampowered.com/app/210970/ | 2026-12-25 | Good and bad reviews by month |
| Steam player reviews, 2,000 | https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ (Valve's review interface) | 2026-12-25 | Rules, places, story, ends, praise, complaints |
| Pictures of the shop page and of players on Steam | listed one by one in `images/index.md` | 2026-12-25 | 04, 02 |

These pages were fetched by the collector; the writer read the saved copies. Nothing else could be opened.

## 2. The reviews

- **Total on Steam:** 18,522 good, 3,446 bad, 84 % (2026-12-25).
- **Saved sample:** 1,000 bad (N1 to N1000) and 1,000 good (P1 to P1000), the most helpful ones of each of ten equal periods between January 2016 and December 2026 (so long, thoughtful reviews are more common here than among all). Bad ones: 741 English, 73 Simplified Chinese, 39 Russian, 33 French, 30 Japanese, 26 German, 21 Korean, rest others. Good ones: 474 English, 225 Simplified Chinese, 97 Russian, 48 Japanese, rest others.
- **How they were read, plainly:** the reading portions show only the first 300 characters of a long review (1,300 of the most helpful ones). 1,351 of the 2,000 are shortened there. Two writers worked one after the other. The first read N1 to N1000 and P1 to P622 in these portions and was stopped early; the second read P623 to P1000 the same way and did not read the first 16 portions again, but tested 20 claims from the notes (right except for two small wordings). In the repair of 2026-12-28 both chance samples and all reviews that were cited then were read to the last word: with the 649 that had never been shortened 1,069 whole reviews. **The cut-off ends of the other 931 (about 814,000 characters) were read last, on the same day, by one more teammate**, in 15 portions; what they added is listed in `_work/notes.md`. So every review has been read to its end, but these 931 in two halves by two different readers, and their beginnings only by one of the two writers, in the portions.
- **"How often" in 08 and 09:** 100 bad and 100 good reviews picked by chance (random seed 99), read to the last word and sorted by hand. A first count had rested on shortened texts and came out too low. The review numbers for each complaint and each merit stand in `_work/notes.md`. One reader's judgement: about 10 either way.
- **Middle play time** (at the time of writing): 9.9 hours bad, 25.2 hours good; longest 806.4 hours. 41 of the bad and 4 of the good ones gave the game back.

## 3. Word lists used for counts

Counts of reviews in which one of the words stands, capital letters ignored. **They are hits, not opinions**: a hit may also say the opposite. A slash between spaces stands for "or".

| Subject | Bad (of 1,000) | Good (of 1,000) | Search words |
|---|---|---|---|
| Repetition | 251 | 79 | `repetiti / repetet / monoton / over and over / same (thing / puzzle / type / kind / basic) / tedious / tedium / 重复 / 千篇一律 / 単調 / 同じ(よう / パズル / こと) / однообраз / одно и то же / répétiti / répète / eintönig / wiederhol / immer (das )?gleich / 반복 / 똑같` |
| Story | 296 | 206 | `no (real  / actual )?(story / plot / narrative / lore) / (story / plot / narrative) / 剧情 / 故事 / ストーリー / 物語 / сюжет / histoire / scénario / Geschichte / Handlung / 스토리 / historia / trama` |
| Pretentious | 132 | 49 | `preten[ts] / pseudo / snob / smug / arrogan / full of itself / up its own / wank / 假大空 / 装逼 / 裝逼 / 故弄玄虚 / 自命不凡 / претенц / псевдо / пафос / prétenti / prétenci / überheb / 意識高い / 허세` |
| Rules, hints | 199 | 211 | `explain / no (hint / instruction / tutorial / guidance / clue) / tutorial / 引导 / 教程 / 教学 / 提示 / 説明 / ヒント / チュートリアル / подсказ / объясн / туториал / обучен / explication / expliqu / erklär / Hinweis / 설명 / 힌트` |
| Sickness | 120 | 116 | `motion.?sick / nause / dizz / vomit / headache / migraine / 晕 / 暈 / 眩晕 / 吐了 / 想吐 / 恶心 / 酔 / укачива / тошн / голов[аыу] бол / mal des transports / nausée / mal de t / übel / kotz / 멀미 / 어지 / mareo` |
| Slow | 107 | 82 | `slow / walking speed / snail / fast.?travel / 太慢 / 缓慢 / 慢吞吞 / 遅い / 遅く / медленн / lent[es]?\b / langsam / 느리 / 느려` |
| Ending | 253 | 203 | `ending / \bfin\b / endings / the end\b / 结局 / 結局 / エンディング / концовк / финал / Ende\b / 엔딩 / anti-?clima` |
| Redo the one before | 69 | 60 | `(previous / last) (puzzle / one / panel) / re-?(do / solve / enter / draw / input) / turns? (itself )?off / 上一(题 / 個 / 个 / 道) / 前の(問題 / パズル) / предыдущ / précédent / vorherig / vorige / 이전` |
| Colour-blind | 36 | 37 | `colou?r.?blind / 色盲 / 色弱 / дальтон / daltoni / farbenblind / 색맹 / 색약 / 色覚` |
| Sound | 67 | 81 | `deaf / hearing / tone.?deaf / sound puzzle / audio puzzle / bird / 听力 / 音痴 / 音盲 / 声音 / 听音 / 聴覚 / 音の / 音階 / звук / птиц / слух / oiseau / Vogel / Vögel / 소리` |
| Flashing | 54 | 35 | `epilep / seizure / flash / flicker / strobe / 癫痫 / 闪 / 光敏 / てんかん / 点滅 / эпилеп / мига / мерца / épilep / 간질 / 광과민` |
| Price | 132 | 80 | `\$ ?\d / \d+ ?(€ / \$ / USD / dollar / euro) / price / expensive / overpriced / 价格 / 太贵 / 原价 / 定价 / 値段 / 高い / цен[аыуе] / дорог / prix / cher\b / teuer / Preis / 가격 / 비싸` |
| Music | 63 | 88 | `no (background )?music / music / soundtrack / 背景音乐 / 音乐 / BGM / 配乐 / 音楽 / музык / musique / Musik / 음악 / 브금` |
| Challenge | 57 | 69 | `challenge (room / area / puzzle / achiev / ending / mode) / the challenge\b / \"challenge\" / timed / time limit / timer / record player / 限时 / 留声机 / 音乐盒 / 時間制限 / タイムアタック / 蓄音機 / на время / граммофон / таймер / chrono / Zeitlimit / 시간 ?제한` |
| Map, lost | 89 | 80 | `no map / \bmap\b / get(ting)? lost / got lost / 地图 / 迷路 / マップ / 地図 / 迷子 / карт[аыу] / заблуд / carte / Karte / 지도 / 길치` |
| Bugs | 28 | 27 | `crash / \bbugs?\b / glitch / stutter / fps drop / freez / savegame / save file / 闪退 / 卡死 / 存档 / 掉帧 / バグ / クラッシュ / セーブ / вылет / баг[иа]?\b / завис / plant(e / é) / absturz / 버그 / 튕 / soft.?lock` |
| Landscape lines | 54 | 74 | `environmental puzzle / obelisk / 方尖碑 / 黑曜石 / 石柱 / 环境谜题 / 環境謎題 / 環境パズル / 風景パズル / オベリスク / обелиск` |
| Phone game | 34 | 15 | `phone game / mobile (game / app) / tablet / iphone / ipad / 手机 / スマホ / мобил / téléphone / Handy(spiel)?\b / 핸드폰 / 모바일` |
| Guide used | 182 | 185 | `guide / walkthrough / look(ed / ing)? (it )?up / youtube / 攻略 / гайд / прохожден / Lösung im / 공략` |
| The maker | 61 | 113 | `jonathan / johnathan / \bblow\b / 吹哥 / ブロウ / Блоу / 블로우` |

**Read hits.** The wish to forget the game and begin again (08-13): searched with `forget / erase / wipe / delete with memory / first time again / olvidar / 消除记忆 / 失忆 / 忘记 / 忘掉 / забыть / 記憶を消 / oublier`, then read; 17 good reviews really say it; the reading of the ends added P44 and P325; all 19 are named in 08-13.

The sentence of the shop page, "treats your time as precious" (09-6): searched with `precious / kostbar / précieu / value (your / my) time / respects? (your / the player's) time`, each hit read, counted only where it speaks of the shop's or the game's own promise (N856, "this game values my time", was found by reading, not by these words): N43 N45 N55 N76 N98 N100 N126 N138 N176 N180 N201 N257 N271 N281 N322 N328 N341 N374 N438 N456 N470 N531 N575 N578 N591 N733 N856 N989 N998, P140 P208 P314.

A line that keeps the rules is refused (09-19): found with `only accept / only one (solution / answer / works) / multiple solutions / won't accept / одно решение / LA solution` and by reading: N65 N153 N279 N282 N424 N510 N583 N585 N708 N757 N785 N792 N827 N884 N887 N904 N910 N947, P152. Players who misread a rule can be among them.

Rules forgotten after a pause (09-15): found by reading, five reviews, named there; surely not all.

### Other games named

| Game | Bad | Good | Search words |
|---|---|---|---|
| The Talos Principle | 113 | 56 | `talos / 塔洛斯 / 塔罗斯 / タロス / талос / 탈로스` |
| Braid | 59 | 66 | `braid / 时空幻境 / 時空幻境 / ブレイド / брейд / 브레이드` |
| Myst / Riven | 69 | 53 | `\bmyst(?!er / if / iq / ic) / riven\b / 神秘岛 / ミスト / мист\b / 미스트` |
| Portal | 72 | 42 | `\bportal / 传送门 / 傳送門 / ポータル / портал / 포탈 / 포털` |
| Sudoku | 35 | 8 | `sudoku / 数独 / судоку / 스도쿠` |
| The Looker | 17 | 5 | `the looker / \blooker\b` |
| Outer Wilds | 12 | 10 | `outer ?wilds / 星际拓荒 / 星際拓荒 / アウターワイルズ` |
| Antichamber | 11 | 11 | `anti-?chamber` |
| Dark Souls | 1 | 14 | `dark souls / 黑魂 / ダークソウル / дарк соу / \bsouls\b` |
| The Room | 12 | 2 | `the room\b` |
| Fez | 3 | 7 | `\bfez\b` |
| Turing Test | 7 | 2 | `turing test` |
| Quern | 6 | 1 | `quern` |
| Obra Dinn | 3 | 2 | `obra dinn / 奥伯拉丁 / オブラ` |
| Superliminal | 1 | 4 | `superliminal / 超阈限 / суперлиминал` |
| Baba Is You | 2 | 2 | `baba` |
| Blue Prince | 1 | 3 | `blue prince` |
| Order of the Sinking Star | 1 | 3 | `sinking star / 沉星` |
| Monument Valley | 1 | 2 | `monument valley / 纪念碑谷` |
| Manifold Garden | 2 | 1 | `manifold` |
| Firewatch | 2 | 1 | `firewatch` |
| Lingo | 0 | 2 | `\blingo\b` |
| Taiji | 1 | 1 | `\btaiji\b` |
| Tunic | 1 | 1 | `\btunic` |
| Stanley Parable | 1 | 1 | `stanley` |
| Lorelei | 2 | 0 | `lorelei` |
| Viewfinder | 0 | 1 | `viewfinder` |
## 4. Seen only as search results, page not opened

Eleven web searches, 2026-12-28. The network refuses these pages; only title and address were seen, so what they say is used with care.

| Address or site | What the title or address says | Used in |
|---|---|---|
| pcgamer.com | Broke 5 million dollars in sales in its first week | 03 |
| godisageek.com | More than 100,000 copies, over 5 million dollars | 03 |
| mcvuk.com | Made 5 million in a week but had not yet earned back its budget | 00 |
| news.xbox.com, 2016-08-23 | Comes to Xbox One on September 13 | 00 |
| toucharcade.com and macrumors.com, 2017-09-20; gameinformer.com, 2017-09-21 | On the App Store for 9.99 | 00, 03 |
| shacknews.com | Free in the Epic Games Store until April 18 (2019) | 03 |
| blog.playstation.com, 2016-01-14; dualshockers.com | Voice actors, among them Ashley Johnson and Phil LaMarr | 05 |
| esrb.org/ratings/34184/the-witness | There is an entry; the age mark is not in the title | 00 |
| gameinformer.com, 2015-09-17 | Release date given five years after the announcement | 00 |
| gameinformer.com, 2011-12-06; fletcher.studio, 2017-05-26; creativebloq.com | Architecture and garden design of the island; making it readable | 04 |
| opencritic.com/game/1557, metacritic.com | Critics' pages, no number seen | none |
| thewitness.fandom.com, thewitness.gamepedia.com | Player wikis with lists of recordings and pillars | none |
| gamepressure.com, trueachievements.com, kotaku.com, gamerevolution.com, tcrf.net, mobygames.com | Guides, the challenge, view settings, left-over files, credits | none |

## 5. What could not be reached and what is missing because of it

| Missing | Why | What it would give |
|---|---|---|
| Press reviews | All outside pages refused by the network settings | Critics' praise and blame in 08 and 09 |
| Player wikis and guides | same | List of 49 recordings, 135 lines, official place names |
| The maker's site and blog (the-witness.net) | same | How it was made, reasons for choices |
| PCGamingWiki | same | Exact settings, key lists, pictures of menus |
| Videos and sound | not possible here | Own judgement of sound, timing and motion |
| Press kit | same | Clean pictures of menus and logo |

**Doubtful or told in more than one way:** time limit of the challenge (5 to 8 minutes), start value of the view (80 or 84), picture step that the game proposes at the start (N153 the highest, N349 a low one), time at the two doors in the mountain (20 seconds, one player), which panels against the clock P680 means (01, part 8), fewest panels for the first ending (fewer than 150, one player), number of years of work (6 to 8), size of the team ("almost 11 people", one player, P432, translated), P223 names Unreal Engine 4 while P3, P286 and P403 speak of the maker's own engine.
