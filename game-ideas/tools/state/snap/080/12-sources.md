# Pummel Party: Sources

## Pages whose saved text was read

| Address | Read on | What came from it |
|---|---|---|
| https://store.steampowered.com/app/880940/ | 2026-12-25 | title, date, maker, price, platform, languages, number of players, shop text, hardware needs, score, pictures (_work/steam/store.md) |
| https://store.steampowered.com/news/app/880940/ | 2026-12-25 | 45 posts and patch notes from 11 August 2018 to 25 September 2024 (_work/steam/news.md); the longest ones are cut off in the saved text, so the last lines of some lists are missing |
| https://steamcommunity.com/achievements/880940 | 2026-12-25 | 31 achievements, 26 of them with name and share (_work/steam/achievements.md) |
| https://steamcommunity.com/app/880940 | 2026-12-25 | players at once, pictures by players |
| https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ | 2026-12-25 | all sums of reviews, share by month (_work/steam/review-history.tsv), 1,000 negative and 1,000 positive reviews (_work/reviews) |

The pictures come from the shop page and from 31 pages of players on Steam; each address stands in images/index.md.

## How the reviews were read

- Saved were 1,000 negative and 1,000 positive ones: the most helpful of each of ten equal periods between September 2018 and December 2026, in all languages. 999 and 997 had text.
- **All 1,996 were read whole**, not only in the shortened portions: the full texts were printed from _work/reviews/raw.jsonl in fourteen parts and read from beginning to end. Languages among the negative ones: English 395, Chinese 225, German 103, Turkish 62, Russian 46, Spanish 44, Brazilian 32, French 16 and others.
- After the draft every board, minigame, item, figure and mode was searched for once more in all texts, with words in several languages.
- As the sample takes the most helpful reviews, the shares show what weighs with readers, not an exact picture of all 58,365 reviews.
- N and P numbers are our own. Names of reviewers were never stored.
- Three positive reviews read like machine-written advertising and contradict the patch notes (P550, P580, P584: over ninety minigames, unknown modes). Nothing was taken from them. P183 and P838 are jokes and were not used for facts.

## Counts

Each word list was searched through the whole texts. Every hit was then looked at in its surroundings; the false ones are named, so that the count can be repeated. "/" separates the words; dots, brackets and question marks are placeholders of the search.

### Word searches with checked hits

| Subject | Side | Words (without regard to capitals) | Raw hits | False, taken out | Added by reading | Result |
|---|---|---|---|---|---|---|
| Connection and drop-outs (09-6) | N | disconnect / reconnect / rejoin / re-?join / timed? ?out / time out / 掉线 / 断线 / 閃退 / 闪退 / 重连 / 重連 / 連線 / 联机.{0,14}(差 / 烂 / 垃圾 / 不行 / 问题 / 圾 / 辣鸡) / 无响应 / 连不上 / 进不来 / 进不去 / désync / verbindungsab / rausgeflogen / fliegt / aus dem spiel gefl / se cae / reconect / desconect / переподключ / дисконнект / вернуться обратно / не могут подключ / bağlan / koptu / connection (issue / error / problem) / connect(ivity / ion) issue / can'?t connect / couldn'?t connect / could not connect / konnte.{0,20}verbind | 105 | N143, N275, N352, N858 | none | **101** |
| Waiting (09-7) | N | slow / too long / takes? (so  / way )?(too )?long / drag(s / ged) on / waiting (for / time / game) / 太长 / 太长 / 时间过长 / 漫长 / 太慢 / 很慢 / 拖沓 / 又臭又长 / 太久 / 太耗时间 / долго / ewig / zu lange / muito tempo de espera / downtime / lent[oa] / 오래 걸 / egregiously long / dauert / 过长 / 很长 / longas | 50 | N97, N165, N201, N504, N528, N622 | none | **44** |
| Strong get stronger (09-4) | N | catch up / come ?back / snowball / 滚雪球 / 翻盘 / 翻盤 / rubber ?band / if you'?re (doing )?bad / losing players / behind / 落后 / 弱者 / 逆転 / 역전 / отстающ / quem está perdendo / leading player / winner.{0,40}item / richest | 30 | N14, N60, N98, N247, N376, N389, N507, N521, N951 | N155, N984 | **23** |
| Where am I (09-8) | N | colou?r ?blind / daltoni / who is who / who'?s who / see (your / my / the) (own )?(character / player) / which character / where (you / i) am / track of your / 找不到自己 / 找自己 / 看不到人物 / IDs over / names? (over / above) / tell (who / where) / find.{0,12}(yourself / your character) / 标示 / 指示器 / игрока.{0,20}сливается / 구분 / farbenblind / unterscheid / diferenc | 16 | N89 | none | **15** |
| Controls (09-2) | N | control / steuerung / 操作 / 手感 / управлен / jank / clunk / clonky / kontrol / 조작 / 操控 / manett | 129 | N16, N18, N28, N88, N101, N191, N196, N225, N295, N392, N743, N781, N844, N988 | none | **115** |
| Luck (09-5) | N | rng / luck / random(ness)? / 运气 / 脸黑 / 看脸 / удач / рандом / лаки / glück / zufall / suerte / azar / sorte / şans / chance / hasard / 운빨 / 운게 / 運ゲ / пофорт | 105 | N42, N52, N68, N75, N78, N82, N95, N118, N155, N158, N167, N188, N191, N196, N209, N212, N218, N231, N456, N519, N587, N618, N629, N661, N664, N711, N713, N745, N766, N781, N784, N851, N984 | none | **72** |
| Empty lists, thrown out (09-11) | N | no (one / body) plays / dead (game / community) / community is dead / lobbies are dead / no players / few (public )?(lobbies / servers) / find(ing)? (a  / an  / any )?(online )?(game / lobb / match) / 踢 / kicked / public lobb / 没人 / 房间.{0,8}(少 / 踢) / нет.{0,12}(игроков / лобби) / серверов 0 / nao tem (ninguem / jogadores) / não tem play / sem jogadores / salas / lobi bul / oda bul | 36 | N209, N239, N356, N471, N619, N732 | none | **30** |
| Left alone by the makers (09-12) | N | abandon / no updates? / not (been )?updat / no longer updated / update this game / devs? (don'?t / dont / can'?t).{0,20}(care / bother / fix) / забросил / 不更新 / 没更新 / neglect / gave up on / given up / бросил | 15 | N188 | N809, N810, N681 | **17** |
| Sound (09-14, 06) | N | sounds? / sound ?effect / music / soundtrack / audio / ton / 音效 / 音乐 / musik / звук / музык / sonido / som / música / müzik / bruitage / 음악 | 36 | N128, N141, N251, N333, N335, N490, N524, N566, N721 | none | **27** |
| Repetition (09-10) | N | repetiti / repeat / same (mini / game / thing) / get(s / ting)? (old / boring / stale) / 重复 / 腻 / 膩 / надоед / приеда / повтор / redondan / enjoa / monoton / sıkıl / sıkıcı / bored | 51 | N64, N82, N130, N132, N155, N165, N323, N327, N337, N668, N706, N826 | none | **39** |
| Ganged up on (09-11) | N | target / team(ing / ed / s)? (up / on / against) / gang up / focus / 针对 / 針對 / focuse / teamen / bull(y / ied) / скоопер / abuse | 25 | N121, N180, N302, N344, N521, N766 | none | **19** |
| Bugs (09-1) | N | bugs? / buggy / bugged / glitch / bugué / buggt / verbuggt / bugget / buglu / buglar / баг[иов] / баг / bugea / bugead / bugado / 버그 / バグ / บัค / забагован / zabugowan / zabugovan / bугує | 131 | N22 | none | **130** |
| Laughing (08-2) | P | laugh / lach / 笑 / смея / риса / risa / ржа / kahkaha / rire / hilari / funny / gülm / лол / 웃 | 87 | P87, P182, P437, P580, P758, P864 | none | **81** |
| Broken friendship (08-1) | P | friendship / friends? (any ?more / left) / lost? (my  / all  / your )?.{0,10}friends / lose.{0,20}friends / 友尽 / 友盡 / 友情 / 绝交 / потеря[лт].{0,15}друз / друзей не / без друзей / потерянных друзей / amistad / amizade / freundschaft / arkadaşlık / dostlu / 우정 / przyjaź / friends? hate / hate (my / your) friends / destroy | 110 | P9, P386, P448, P492, P545, P637, P640, P690, P994 | none | **101** |
| Workshop (08-4) | P | workshop / 创意工坊 / mods? / мастерск / workchop / atölye / мод(ы / ов / ами) / modding / worshop / community maps / воркшоп / 模组 / custom (map / game / mini) | 86 | P18, P55, P180, P213, P216, P298, P320, P335, P352, P358, P424, P425, P440, P454, P488, P490, P497, P550, P633 | none | **67** |
| Minigames good (08-3) | P | (mini-?games? / minispiele / minijuegos / mini-?jeux).{0,40}(fun / great / good / awesome / blast / amazing / diverse / vari / toll / lustig / divertid / diversos / géniaux / gut) / (fun / great / good / variety of / diverse / unique).{0,20}mini-?games / 小游戏.{0,14}(多 / 好玩 / 有意思 / 有趣) / много.{0,20}мини-?игр / разнообраз.{0,20}мини | 90 | P18, P19, P159, P169, P181, P213, P256, P335, P353, P550 | none | **80** |
| Certain items (08-10) | P | rocket / boxing glove / shotgun / bees / beehive / giga laser / 火箭 / 拳套 / 散弹 / 霰弹 / 蜂 / ракет / перчатк / rakete / boxhandschuh / cohete / foguete / luva / giant laser / 激光炮 / weapons? (are / is) / items? (are / is) | 27 | P12, P48, P81, P300, P751 | none | **22** |
| Look (08-11, 04) | P | graphic / art ?style / visual / 画面 / 画风 / 美术 / график / grafik / gráfic / cute / stylized / cartoon | 57 | P15, P118, P147, P170, P178, P204, P321, P466, P483, P545, P656, P671, P679, P873 | none | **43** |
| Quickly learned (08-12) | P | easy to (learn / pick / play / understand / get) / simple (to / rules / controls) / 上手 / leicht zu / einfach zu / fácil (de / para) / прост(ая / ые / о / ой)  / basit / kolay / casual / 简单 | 44 | P24, P44, P178, P225, P325, P369, P380, P500, P550, P597, P798, P803, P806, P883, P917 | none | **29** |
| Nearest to the model (08-5) | P | better than mario / mario party (but / on pc / for pc / for adults / killer / on steroids) / (best / closest).{0,40}mario / 比马.{0,8}(好 / 强) / besser(e / es)? (als )?mario / mejor que (el )?mario / melhor que (o )?mario / лучше.{0,14}марио | 34 | none | none | **34** |
| Minigames poor (09-3) | N | mini-? ?(games? / spiele? / jeux / juegos? / giern? / gry / oyun).*.{0,45}(bad / boring / suck / terrible / awful / garbage / trash / not fun / unfun / aren'?t (that )?(fun / even) / worst / lame / meh / mundane / clunky / janky / langweil / schlecht / scheiß / unausgereift / einfallslos / kötü / çöp / berbat / sıkıcı / chatos / ruin / aburrid / malos / nuls? / mauvais / скучн / говно / плох) / (boring / bad / terrible / shitty / awful / worst / lame / trash / garbage / uninspired / mediocre / langweilige / schlechte).{0,18}mini-? ?(games? / spiele / jeux / juegos) / 小游戏.{0,14}(烂 / 垃圾 / 无聊 / 难玩 / 差 / 一般 / 弱智 / 不好玩) | 78 | N5, N12, N167, N282, N494, N779, N815, N822, N839 | none | **69** |

### Counts put together by reading

Collected from the hits of several words and from the notes made while reading. Every review that counts is named.

| Subject | Reviews that count | Result |
|---|---|---|
| Settings praised (08-7) | P23, P57, P81, P102, P121, P147, P154, P204, P285, P320, P446, P457, P483, P499, P506, P547, P574, P608, P620, P623, P676, P678, P708, P840, P861, P863, P873, P902, P937 | **29** |
| One room, family (08-6) | P11, P13, P14, P39, P41, P56, P58, P60, P72, P100, P102, P105, P127, P226, P248, P271, P329, P498, P533, P571, P574, P605, P677, P690, P692, P730, P734, P750, P798, P800, P820, P857, P946, P951, P963, P996 | **36** |
| Bots with approval (08-13) | P52, P60, P61, P92, P99, P121, P153, P181, P212, P219, P308, P320, P336, P391, P402, P410, P421, P483, P536, P547, P549, P561, P574, P638, P653, P667, P678, P680, P700, P727, P730, P854, P914, P984, P986 | **35** |
| Price good (08-8) | P8, P26, P29, P48, P83, P86, P92, P168, P216, P219, P248, P271, P272, P275, P285, P290, P298, P320, P360, P370, P411, P474, P520, P600, P606, P650, P658, P671, P676, P730, P755, P766, P832, P837, P857, P875, P937 | **37** |
| Wait for a sale (08-8) | P97, P135, P160, P161, P175, P181, P191, P193, P242, P243, P256, P345, P383, P475, P499, P506, P545, P571, P573, P641, P679, P698, P704, P709, P785, P789, P968 | **27** |
| Thanks for updates (08-9) | P8, P13, P23, P25, P46, P54, P80, P109, P110, P112, P113, P120, P121, P161, P212, P216, P226, P285, P379, P493, P511, P512, P514, P551, P690, P692, P695, P702, P737, P739, P938 | **31** |
| Not worth the money (09-13) | N4, N16, N46, N60, N64, N99, N100, N158, N191, N197, N201, N219, N252, N286, N320, N330, N335, N373, N404, N469, N475, N576, N632, N647, N651, N656, N662, N665, N682, N779, N877, N885, N902, N951, N987 | **35** |
| Nothing explained, no practice (09-9) | N30, N76, N113, N115, N223, N226, N249, N262, N321, N392, N546, N564, N588, N675, N722, N764, N779, N808, N815, N870, N907, N984 | **22** |
| Present box (09-15) | N70, N115, N227, N283, N302, N532, N538, N542, N752, N767, N769, N876, N959, N985 | **14** |
| Awards (09-16) | N150, N196, N296, N631, N656, N754, N813, N828, N939, N942, N984 | **11** |
| Bots bad (09-17) | N10, N82, N158, N187, N239, N246, N247, N256, N635, N719, N784, N821, N822, N978 | **14** |
| Translation bad or missing (09-9) | N43, N156, N162, N173, N190, N308, N321, N374, N472, N656, N675, N815 | **12** |
| Look bad (04) | N46, N76, N132, N341, N448, N514, N576, N617, N629, N668, N670, N674, N681, N711, N732, N779, N786, N839, N877, N882, N968, N984 | **22** |
| Jerky frames, crashes from load, bad optimisation (09-21, 04) | N11, N28, N33, N114, N162, N190, N197, N221, N222, N310, N312, N500, N517, N555, N580, N599, N717, N725, N815, N881 | **20** |
| Remote Play Together works badly or not (09-19) | N102, N140, N238, N295, N329, N678, N903 | **7** |
| Remote Play Together recommended (01, 09-19) | P119, P205, P212, P239, P267, P331, P442 | **7** |
| Minigames always the same course (09-10) | N51, N52, N60, N95, N105, N165, N167, N191, N196, N218, N229, N231, N249 | **13** |

### Word lists behind four of these counts (added at the first repair, 2026-12-30)

| Subject | Side | Words | Raw hits | False, taken out | Added by reading | Result |
|---|---|---|---|---|---|---|
| Bots with approval | P | bot(s) / AI / 机器人 / 人机 / 电脑 / ботами / ботов | 65 | P9, P14, P18, P27, P56, P62, P96, P106, P182, P229, P231, P315, P350, P371, P432, P472, P516, P518, P533, P543, P599, P646, P679, P683, P731, P769, P798, P863, P887, P889, P918, P935 | P336, P984 | **35** |
| Awards at the end | N | 结算 / random trophies / pummel awards / end of game awards / al final de la partida / 结尾给奖励 / в конце / after the game | 14 | N133, N247, N821 | none | **11** |
| Look bad | N | ugly / 丑 / feio / некрас / не приятная в графике / graphics / gráficos / grafiki / 画面 / 美术 / visual(s) / art direction / art assets / character design / low-poly / безлик | 34 | N49, N56, N103, N197, N239, N312, N323, N335, N408, N566, N750, N999 | none | **22** |
| Jerky frames, load, optimisation | N | fps / frame rate / frame drop / 掉帧 / 优化 / optimis / optimiz / otimiz / stutter / freezer / pesado / 显卡 / 1080ti | 24 | N331, N554, N628, N850 (they mean the servers) | none | **20** |

Remote play: remote play / remote / 远程 / remoto in both sides, every hit read; N186, N323 and P758 don't count, P641 only says that it can't be mixed with the online mode.

Raw hits that were not checked one by one, and are called raw in the text: the model game's name N 135, P 183; bugs P 45; connection P 22; luck P 59; needing friends N 19, P 40; Monopoly and its Chinese name N 14, P 32.

Shares by year in 09 come from the first table, by the date of the review.

## Seen only as search results, page not opened

The network of this computer refuses all outside pages. A web search still shows titles and addresses (seven searches on 2026-12-30). Nothing in this manual rests on them except that such pages exist.

| Address | What the title says |
|---|---|
| https://www.mobygames.com/game/114181 | entry of the game in a database |
| https://www.trueachievements.com/game/Pummel-Party/achievements | achievements of the Xbox version |
| https://www.gamepressure.com/games/pummel-party/zc6105 | encyclopedia entry |
| https://steamah.com/pummel-party-an-overall-guide/ | general guide |
| https://gameplay.tips/guides/9298-pummel-party.html | guide to the items |
| https://earlyguides.com/pummel-party/maps | guide to the boards |
| https://gamepretty.com/pummel-party-all-items-guide/ | guide to all items |
| https://www.xbox.com/en-US/games/store/1/9P1V4FPR7NBL | shop page for Xbox |
| https://store.playstation.com/concept/10000367 | shop page for PlayStation; online play needs the paid membership |
| https://store.playstation.com/en-us/product/UP5632-CUSA45939_00 | shop page for PlayStation (address cut off after this point) |
| https://ec.nintendo.com/AU/en/titles/70010000068065 | shop page for Nintendo |
| https://www.dekudeals.com/items/pummel-party | price comparison for consoles |
| https://www.psu.com/games/pummel-party-news-reviews-videos/ | overview page on PlayStation |
| https://www.gamespark.jp/article/2018/10/08/84359.html | short interview with the makers, in Japanese, October 2018 |
| https://steamspy.com/dev/Rebuilt+Games | estimates for the maker's games |
| https://opencritic.com/game/11082/pummel-party/reviews | page for press reviews |
| https://legacy.prod.metacritic.com/game/pc/pummel-party | page for press reviews, PC |
| https://legacy.prod.metacritic.com/game/switch/pummel-party | page for press reviews, Switch |
| https://steambase.io/games/pummel-party | statistics |
| https://steamdb.info/app/880940 | statistics |

## Refused or not found

| What | Where looked | Result |
|---|---|---|
| Any page outside Steam's saved texts | network rules of this computer | refused, not tried again by other ways |
| Press reviews and their scores | search 5 | only titles |
| Official workshop wiki, https://workshop.pummelparty.com/ | named in the news of 2022-12-08 | not opened |
| Age rating, sales, length statistics | shop text, news, all reviews, searches 6 and 7 | not found |
| Release dates and scores of the console versions | news, reviews, search 3 | not found, only shop titles |
| Why the picture jerks on some computers; whether the bots' level can be changed during a match; health after a revival; sets of button settings | news, reviews, pictures | not found |
| Official name of the desert board | news, reviews, pictures | not found |
| Complete list of keys; damage of shotgun and wrecking ball; amount healed by the health pack; prices of hats and capes | news, reviews, pictures | not found |
| What one does in Swift Shooters, Cannon Circle and Traffic Theft | news, reviews, pictures | not found |
| Five of the 31 achievements | saved list | cut off |
| Composer, tools for sound and graphics | reviews, news | not found |
