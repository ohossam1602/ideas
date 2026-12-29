# Dying Light: Sources

## 1. What was used

| Source | Where it lies | Read on | What came from it |
|---|---|---|---|
| Steam store page, https://store.steampowered.com/app/239140/ | `_work/steam/store.md` | saved 2026-12-25, read 2026-12-28 and 29 | price, languages, platforms, age, system needs, description, editions |
| Steam achievements, https://steamcommunity.com/achievements/239140 | `_work/steam/achievements.md` | the same | 26 of 78 achievements with shares |
| Steam news and patch notes of the maker, 294 posts from 2015 to December 2026, https://store.steampowered.com/news/app/239140/ | `_work/steam/news.md` | the same; all of it read | patches, events, packs, add-ons, names of makers |
| Steam review history by month | `_work/steam/review-history.tsv` | the same | best and worst months |
| Steam reviews by players, 1,000 negative and 1,090 positive with text, 20 languages, through https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ | `_work/reviews/` | 2026-12-28 and 29; every one read whole | nearly everything on play, story, feeling, faults |
| 61 pictures: 14 from the Steam store page, 47 screenshots by players from https://steamcommunity.com/app/239140/screenshots/ | `images/`, each with its address in `images/index.md` | 2026-12-29 | look, screen signs, some quest names |

**Second search, 29 December 2026.** After the first check all saved reviews (all languages, Russian, Chinese, Japanese and Korean spellings included) and all Steam posts were searched again for each chapter, place, character, enemy, weapon kind, mode and add-on named in 02 and 05. It brought the jammers, the full last fight, New Game Plus, the numbers of versus play, the feats of the Bozak Horde, Hellraid's updates, about 20 more quests, the other people one can play, and a few keys. No web search was used for it.

**How a source is named in the other files:** N12 is negative review 12, P34 is positive review 34 of the saved sample; names of the writers were not kept. Steam with the date 2020-08-13 is the post of that day in the news file.

## 2. How the reviews were read
- Fetched from Steam: 1,000 negative and 1,099 positive reviews, spread over all years. 9 positive ones had no text to work with. That leaves 1,090.
- Languages of the negative ones: 407 English, 231 Simplified Chinese, 124 Russian, 68 Japanese, 44 Turkish, 24 Korean, others. Positive: 311 Simplified Chinese, 308 English, 136 Russian, 86 Brazilian Portuguese, 78 Turkish, 46 Spanish, others.
- All were read whole by the writer, in their own language. No automatic translation was at hand; the writer translated.
- The sample isn't the whole: Steam counts 479,237 positive and 24,116 negative reviews. Shares inside the sample say how often a thing is named among people who wrote, not among all players.

### Counts by hand (among the 1,000 negative reviews)
Method: word search over the whole texts, then each hit read in its context, then the real complaints counted. Complaints in other words may be missing, so each number means "at least".

| Complaint | Words searched (in short) | Count | Reviews |
|---|---|---|---|
| adverts and films for later games (09-7) | ads, advert, trailer, launcher, реклам, 广告, 広告, reklam, propagand | 44 | N52, N65, N82, N346, N360, N393, N405, N421, N502, N570, N571, N573, N575, N577, N578, N605, N617, N624, N673, N741, N792, N849, N854, N855, N858, N859, N860, N861, N862, N865, N866, N870, N871, N872, N876, N877, N879, N882, N885, N888, N899, N913, N917, N998 |
| last fight as chain of keys (09-4) | qte, quick time, final boss, last boss, финальн, быстрых нажат, 最终boss, 最终战, ラスボス | 58 | N7, N9, N28, N39, N59, N66, N97, N133, N144, N172, N201, N202, N211, N216, N239, N241, N247, N260, N273, N275, N286, N304, N376, N407, N433, N458, N463, N466, N501, N513, N531, N547, N577, N588, N597, N621, N637, N669, N695, N712, N719, N728, N730, N736, N737, N755, N786, N795, N800, N892, N894, N909, N937, N958, N965, N970, N985, N999 |
| frames, optimisation, laptops (09-3) | fps, frame rate, optimis/z, lag, stutter, laptop, оптимиз, лаг, ноутбук, 优化, 掉帧, 笔记本, 最適化, otimiz | 115 | N5, N11, N12, N13, N14, N17, N18, N23, N27, N29, N32, N53, N58, N83, N91, N128, N146, N246, N255, N263, N279, N344, N345, N347, N380, N382, N388, N394, N399, N404, N427, N437, N447, N467, N476, N478, N485, N493, N496, N514, N515, N517, N526, N533, N539, N541, N544, N547, N550, N559, N564, N567, N572, N580, N583, N584, N593, N594, N595, N596, N606, N625, N630, N631, N634, N636, N640, N646, N660, N670, N675, N679, N686, N693, N704, N707, N711, N713, N718, N721, N729, N731, N746, N750, N763, N780, N792, N793, N796, N807, N820, N829, N833, N844, N847, N852, N857, N869, N873, N874, N875, N878, N886, N900, N907, N908, N921, N923, N939, N945, N949, N951, N958, N978, N984 |
| crashes or no start (09-3) | crash, вылет, 闪退, 崩溃, クラッシュ | 49 | N27, N35, N84, N96, N98, N146, N148, N170, N171, N193, N248, N256, N257, N277, N279, N280, N292, N297, N300, N308, N321, N327, N328, N329, N330, N334, N389, N399, N403, N411, N438, N453, N478, N479, N492, N493, N531, N579, N599, N605, N652, N676, N698, N715, N733, N812, N815, N884, N939 |
| nausea, dizziness, headache (09-13) | motion sick, nause, dizz, headache, укачив, 晕, 酔, fov | 21 | N83, N203, N204, N208, N244, N290, N326, N343, N359, N384, N424, N448, N507, N553, N635, N722, N810, N892, N942, N956, N988 |
| lost or reset progress (09-11) | save near lost, gone, deleted, reset; сохран, 存档, セーブ | 22 | N25, N185, N279, N288, N321, N327, N331, N334, N354, N432, N446, N473, N599, N723, N741, N814, N817, N827, N853, N864, N911, N964 |
| no save by hand or far checkpoints (09-11) | checkpoint, save, сохран, 存档, セーブ | 11 | N9, N154, N277, N317, N341, N694, N891, N916, N948, N988, N994 |
| cheats and hacking (09-9) | cheat, hack, modder, читер, 外挂, 开挂, 作弊, 修改器, チート, hile | 28 | N86, N122, N124, N138, N145, N185, N197, N211, N242, N259, N261, N274, N319, N320, N348, N401, N424, N440, N534, N542, N549, N551, N687, N785, N788, N814, N964, N967 |
| enemies from nowhere or without end (09-5) | spawn, respawn, behind you/me, спавн, 刷新, 刷怪, 湧, リスポ | 54 | N34, N92, N102, N139, N146, N154, N174, N206, N212, N232, N234, N241, N250, N254, N304, N318, N339, N340, N358, N471, N531, N568, N597, N633, N642, N662, N674, N678, N694, N696, N697, N722, N726, N738, N739, N743, N756, N800, N811, N837, N838, N842, N843, N880, N896, N899, N903, N904, N933, N958, N979, N982, N986, N992 |
| enemies that take too many hits (09-8) | sponge, bullet proof, number of hits/shots/swings, 血量, 刮痧, 硬い, stamina | 29 | N54, N71, N129, N139, N181, N202, N206, N250, N266, N286, N342, N490, N523, N548, N581, N637, N662, N669, N671, N689, N700, N738, N743, N762, N802, N838, N863, N892, N899 |
| finale alone in co-op (09-15) | solo, alone, single player with finale, end, last mission; 单人, 一人, один | 17 | N29, N51, N191, N272, N428, N451, N466, N491, N498, N501, N591, N609, N734, N768, N786, N787, N866 |
| lock game (09-16) | lock pick, взлом, отмыч, 开锁, 撬锁, ピッキング | 14 | N59, N64, N161, N260, N426, N505, N568, N597, N678, N728, N755, N958, N960, N982 |
| Japanese edition (09-14) | all 68 negative reviews in Japanese read | 19 | N1, N40, N41, N42, N43, N44, N45, N48, N73, N74, N76, N106, N107, N108, N116, N117, N118, N153, N243 |
| hook or gear taken away (09-10) | take/took away, remove, disable, lose near hook, gear, weapons, items; 没收, 禁用, ban, отбира, забира, 没収, 取り上げ | 27 | N63, N66, N69, N161, N260, N286, N343, N433, N457, N466, N531, N548, N554, N560, N585, N592, N597, N674, N712, N891, N919, N924, N932, N941, N960, N971, N982 |
| weapons that break (09-6) | durab, break, repair, 耐久, 修理, 维修, прочност, ломает, чинит, 壊れ, kırıl | 48 | N4, N32, N37, N46, N50, N66, N133, N146, N149, N155, N161, N177, N195, N200, N207, N218, N230, N246, N284, N303, N314, N316, N362, N364, N366, N390, N392, N433, N468, N512, N523, N531, N536, N671, N672, N695, N699, N702, N722, N744, N747, N772, N837, N838, N947, N977, N982, N985 |
| car and empty country of The Following (09-12) | buggy, car, the following, багги, машин, 信徒, 开车, 载具, バギー | 22 | N38, N80, N89, N91, N92, N130, N143, N167, N235, N265, N337, N341, N513, N532, N537, N752, N781, N818, N952, N953, N958, N983 |
| repetition, errands, boredom, grind (09-1) | repetit, fetch, errand, boring, tedious, grind, monoton, однообраз, однотип, принеси, скучн, 重复, 跑腿, 无聊, 枯燥, 乏味, おつかい, お使い | about 98, of them about 55 errands | 149 hits read, 51 meant something else; errands: N3, N7, N10, N29, N37, N61, N64, N72, N125, N128, N149, N155, N167, N173, N181, N213, N217, N218, N276, N291, N298, N318, N337, N370, N372, N382, N383, N390, N431, N442, N457, N465, N512, N513, N528, N557, N647, N674, N678, N684, N693, N753, N768, N774, N806, N818, N821, N899, N924, N963, N967, N969, N979, N983, N985; repetition or boredom without errands: N16, N26, N27, N59, N63, N102, N134, N142, N174, N205, N231, N253, N256, N284, N285, N308, N351, N358, N366, N374, N458, N605, N651, N659, N662, N664, N672, N681, N682, N696, N700, N738, N755, N758, N794, N837, N863, N906, N915, N935, N973, N977, N986 |

### Word hits (not read as an opinion)
A hit says only that the word stands there. The patterns are given as used, letter case ignored.

| Subject | Pattern | Of 1,000 negative | Of 1,090 positive |
|---|---|---|---|
| parkour | `park[ou]+r\|паркур\|跑酷\|パルクール\|파쿠르\|free.?runn\|parcour` | 277 | 464 |
| night / Volatiles | `\bnight\|\bnoche\|\bnoite\|ноч\|夜晚\|夜魔\|晚上\|黑夜\|夜の\|夜は\|夜に\|夜間\|\bgece\|\bnoc[yąa]?\b\|\bnuit\|\bnacht\|밤\|volatile\|volátil\|прыгун` | 123 | 405 |
| co-op / friends | `co.?op\b\|cooperat\|кооп\|friends\|друзь\|друг[аоу]?м\|联机\|朋友\|好友\|协力\|協力\|マルチ\|amig[oa]s\|arkadaş\|znajomy\|친구` | 186 | 320 |
| story | `\bstor(y\|ies)\|сюжет\|剧情\|故事\|ストーリー\|histór\|histori\|hikaye\|fabuł\|스토리\|storyline\|劇情` | 340 | 525 |
| side quests | `side.?quest\|side.?mission\|sidequest\|побоч\|支线\|サブクエ\|サイドクエ\|secund[aá]ri\|yan görev\|支線` | 73 | 180 |
| grappling hook | `grappl\|hook\b\|крюк\|кошк\|钩爪\|抓钩\|勾爪\|フック\|gancho\|kanca\|\bhak\b` | 80 | 87 |
| QTE | `\bqte\|quick.?time` | 50 | 15 |
| weapon breaking / repair | `durab\|repair\|weapon.{0,25}(break\|broke)\|break.{0,20}weapon\|прочност\|почин\|ломает\|耐久\|修理\|维修\|durabil\|repar` | 65 | 65 |
| atmosphere / fear | `atmos\|scar(y\|ed\|ier)\|terrif\|creepy\|атмосфер\|страшн\|氛围\|恐怖\|怖\|miedo\|medo\|korku\|ambienta\|klimat` | 54 | 214 |
| music / sound | `music\|soundtrack\|\bost\b\|музык\|саундтрек\|音乐\|音樂\|bgm\|音楽\|música\|müzik\|muzyk\|sound\|звук\|音效` | 43 | 148 |
| graphics | `graphic\|visual\|графи\|画质\|画面\|グラフィ\|gráfic\|grafik` | 104 | 280 |
| optimisation, fps | `\bfps\b\|frame.?rate\|optimi[sz]\|оптимиз\|优化\|帧\|lag\b\|лаг\|stutter\|最適化\|otimiz\|fps` | 146 | 142 |
| crash | `crash\|вылет\|闪退\|崩溃\|クラッシュ\|çök\|kras?z` | 51 | 27 |
| motion sickness | `motion.?sick\|nause\|晕\|укачив\|тошн\|3D酔\|酔\|mareo\|enjoo\|mide bulan\|멀미\|暈` | 21 | 39 |
| better than Dying Light 2 | `better than (the )?(second\|sequel\|2\|dl2\|dying light 2\|part 2)\|than dying light 2\|than dl2\|лучше (второй\|2)\|比(2\|二代\|第二部)` | 3 | 6 |
| cheater / hacker | `cheat\|hack(er\|ed)\|читер\|外挂\|开挂\|作弊\|チート\|\bhile` | 42 | 26 |
| repetitive / fetch | `repetit\|fetch\|однообраз\|однотип\|принеси\|重复\|跑腿\|おつかい\|お使い\|tekrar eden\|monoton\|boring\|скучн\|无聊` | 122 | 93 |
| buggy (The Following) | `\bbuggy\|\bbuggies\|багги\|\bcar\b\|машин\|开车\|载具\|车子` | 48 | 76 |
| Dead Island | `dead island\|死亡岛\|デッドアイランド\|\bDI\b` | 70 | 147 |
| Mirror's Edge | `mirror.?s.{0,2}edge\|镜之边缘\|ミラーズ` | 25 | 61 |
| Far Cry | `far ?cry\|孤岛惊魂\|ファークライ` | 24 | 33 |
| Left 4 Dead | `left ?4 ?dead\|l4d\|求生之路` | 14 | 32 |
| Assassin's Creed | `assassin\|刺客信条\|アサシン` | 16 | 23 |
| Skyrim / Witcher / Fallout | `skyrim\|witcher\|fallout\|ведьмак\|巫师` | 14 | 24 |
| Dying Light: The Beast | `the beast\|困兽` | 13 | 13 |
| Resident Evil | `resident evil\|biohazard\|バイオハザ\|生化危机` | 6 | 10 |
| Borderlands | `borderlands\|无主之地\|ボーダーランズ` | 4 | 7 |
| Days Gone | `days gone\|往日不再` | 1 | 2 |
| Dead Rising | `dead rising\|丧尸围城\|デッドライジング` | 8 | 17 |
| price / sale | `\bsale\b\|discount\|\bprice\|скидк\|打折\|セール\|promo\|indirim\|wyprzeda\|oferta\|折扣` | 81 | 151 |
| ads / launcher | `\bads?\b\|advert\|реклам\|广告\|広告\|trailer\|reklam\|propagand` | 52 | 16 |
| lock-picking | `lock.?pick\|взлом\|отмыч\|开锁\|撬锁\|ピッキング\|ロックピック` | 19 | 21 |
| gore / dismember | `gore\|gory\|dismember\|расчлен\|кров\|血腥\|断肢\|ゴア\|欠損\|sangre\|sangue` | 20 | 50 |
| Hellraid | `hellraid\|地狱突袭\|хеллрейд` | 10 (11 with хелрейд) | 25 |
| Bozak | `bozak\|бозак\|波札克\|博扎克\|巴札克` | 9 (12 with ボザ and 波扎克) | 34 |
| The Following | `the following\|信徒\|последовател` | 71 | 158 |

### Samples
To see how many hits are praise or complaint, random hits were drawn (fixed start number 93, so that the draw can be repeated) and judged by reading the words around the hit, or the whole review when unclear. These are judgements, so the numbers are rounded.

| Subject | Side | Drawn | Result |
|---|---|---|---|
| story | negative | 40 | 27 complaints |
| story | positive | 40 | about 22 praise, 4 call it weak |
| parkour | positive | 30 | about 22 praise, 1 complaint |
| night | positive | 30 | about 17 name it as a strength |
| co-op, friends | positive | 30 | about 18 praise |
| graphics | positive | 30 | about 25 praise |
| side quests | positive | 30 | about 14 praise, 3 complaints |
| grappling hook | positive | 30 | about 21 praise, 3 critical |
| music, sound | positive | 25 | nearly all praise |
| price | positive | 30 | nearly all "worth it" or "wait for a sale" |

## 3. Seen only as search results, page not opened
Seven searches on 2026-12-29. The search gives titles and addresses only. Nothing but the title was used.

| Search | Addresses |
|---|---|
| 1. score and press reviews | legacy.prod.metacritic.com/game/pc/dying-light/critic-reviews ; opencritic.com/game/123/score/reviews ; gameinformer.com/games/dying_light/b/pc/archive/2015/02/02/dying-light-game-informer-review.aspx ; www.metacritic.com/game/1300183671/ ; www.gamereactor.eu/?p=24103 |
| 2. encyclopedia, release | en.Wikipedia.com/wiki/Dying_Light ; gaming.yugatech.com/games/dying-light/ (its title gives 27 January 2015 as the release date) ; www.gamepressure.com/games/dying-light/ |
| 3. settings and keys | community.pcgamingwiki.com/topic/1144-pc-report-dying-light/ ; www.gosunoob.com/dying-light/controls-keyboard-commands-on-ps4-xbox-one-and-pc/ |
| 4. length | www.gamepressure.com/dyinglight/appendix/z7d0ab |
| 5. press reviews | www.gamesradar.com/uk/dying-light-review/ ; www.videogamer.com/reviews/dying-light-review ; www.pcworld.com/article/2879134/dying-light-review-this-fun-free-running-zombie-slaughterfest-trips-over-the-details.html |
| 6. age ratings | www.esrb.org/ratings/33770/Dying+Light/ ; www.esrb.org/ratings/34296/dying-light-the-following-enhanced-edition/ ; www.commonsensemedia.org/game-reviews/dying-light |
| 7. talks with the makers | www.thesixthaxis.com/2014/12/04/techlands-maciej-binkowski-on-dying-lights-zombies-survival-parkour/ ; www.impulsegamer.com/tymon-smektala-interview-producer-dying-light/ ; www.mcvuk.com/development-news/the-vaulting-dead-implementing-first-person-parkour-in-dying-light/ ; gamingbolt.com/dying-light-interview-developing-the-perfect-open-world-zombie-game ; www.gamesradar.com (title on ten years of the game; its full address was cut off) |

## 4. What could not be reached
The network settings of this computer refuse every outside page. So these weren't opened: press reviews, encyclopedias, fan wikis, settings pages, age rating pages, talks with the makers, films of play.

## 5. What could not be found
| Missing | Where was looked |
|---|---|
| Team size, cost, sales by the maker for this part alone | store page, all 294 posts, reviews |
| PEGI content notes (the age 18 rests on P30 alone) | store page, search 6 |
| Full lists of weapons, abilities, blueprints, quests and their exact names | posts and reviews; names seen are in 02 |
| 52 of the 78 achievements | the saved page shows 26 |
| Pictures of menus, ability trees, bag, shop, map | 74 picture candidates |
| Control list for each platform | store page, reviews; one title in search 3 |
| Looks of Brecken, Zere, Camden, Troy and others (for Lena only one player's comparison, P16) | pictures and reviews |
| Conditions of the third ending of The Following | N143, P902, P294, P226, P526 name it, none says how it is reached |
| What happens in "The Clinic", the doll house and the child with the dog | posts and reviews hold only the names |
| Most exact numbers inside the game (health, damage, speeds); those of versus play stand in Steam, 2022-05-03 | posts and reviews |
| Voice actors except one | reviews |
| What the press said | search 1 and 5 give titles only |

## 6. How sure is what stands here
- **Sure:** store facts, dates and texts of posts, things seen in pictures.
- **Good:** what several players tell in the same way, such as the story, the rules of night, the last fight.
- **Weaker:** what one player tells. Then only one number stands behind it.
- **Guess:** marked "(guess)" or "estimate".
- Two players retold the whole story in Chinese (P900, P1011). They differ in small things: why Crane goes to the Old Town, and whether Rahim was alone at the nest. P1011 also calls Rahim the head of the survivors and Jade his younger sister; P900 and N761 have Jade as the older sister, and the manual follows them.
