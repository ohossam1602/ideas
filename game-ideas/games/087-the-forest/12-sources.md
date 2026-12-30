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
| 7 Music | rawg.io/creators/gabe-castro; mobygames.com/company/22108/endnight-games-ltd/; tunefind.com/game/the-forest-2018; gabecastro.bandcamp.com/community; pcgamer.com/au/the-forest-early-look-scavenging-and-survival-in-a-land-of-clever-cannibals | the name searched for appears, but no title says that this person wrote the music; so only a guess in 06 |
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
| D01 | swarms | negative | 44 of 1000 | 16 of 20 | constant attack, endless waves, overwhelming, relentless |
| D02 | base useless or smashed | negative | 45 of 1000 | 18 of 20 | pointless base, no reason to build, destroys the base |
| D03 | caves dark, maze, too much of it | negative | 59 of 1000 | 15 of 20 | cave near dark, maze, lost, boring, same |
| D04 | no guidance | negative | 60 of 1000 | 14 of 20 | no tutorial, look it up, wiki, no clue |
| D05 | bugs and crashes | negative | 372 of 1000 | 19 of 20 | bug, glitch, crash, freeze |
| D06 | save or progress lost | negative | 52 of 1000 | 19 of 20 | lost save, lost items, corrupted, no autosave |
| D07 | other players: cheats, kicks, griefing | negative | 27 of 1000 | 16 of 20 | cheater, hacker, kicked, banned, griefer |
| D08 | connection and co-op faults | negative | 72 of 1000 | 14 of 20 | desync, disconnect, cannot join, lag, server broken |
| D09 | unfinished, slow or dropped | negative | 77 of 1000 | 18 of 20 | unfinished, abandoned, slow updates, still alpha |
| D10 | boring, repetitive or empty | negative | 186 of 1000 | 18 of 20 | boring, repetitive, nothing to do, empty |
| D11 | combat | negative | 52 of 1000 | 20 of 20 | combat near clunky, bad, stiff; bullet sponge |
| D12 | grind: logs, sticks, carry limits | negative | 41 of 1000 | 15 of 20 | grind, chop trees for hours, carry only two |
| D13 | controls, inventory, interface | negative | 33 of 1000 | 17 of 20 | inventory, menu, controls near clunky, confusing; rebind |
| D14 | performance | negative | 86 of 1000 | 17 of 20 | optimised, fps, stutter |
| D15 | survival too easy, no stakes | negative | 28 of 1000 | 12 of 20 | too easy, no challenge, suitcases respawn |
| D16 | story or ending | negative | 69 of 1000 | 12 of 20, 4 more meant faults at the end | story, plot, ending, boss near bad, weak, disappointing |
| D17 | death costs too much, far respawn | negative | 26 of 1000 | 14 of 20 | die near plane, lose everything, start over |
| D18 | VR | negative | 16 of 1000 | 16 of 16 speak of VR, 9 call it bad | VR |
| D19 | price or regional price | negative | 30 of 1000 | 17 of 20 | price, expensive, region |
| D20 | motion sickness, eye strain | negative | 12 of 1000 | 8 of 12 | motion sickness, dizzy, nausea |
| L01 | better with friends | positive | 443 of 987 | 15 of 20 | with friends, co-op, multiplayer |
| L02 | fear and atmosphere | positive | 369 of 987 | 18 of 20 | scary, horror, atmosphere, tense |
| L03 | enemy behaviour | positive | 62 of 987 | 16 of 20 | AI, cannibals near smart, amazing |
| L04 | building freedom | positive | 106 of 987 | 11 of 20 | building near fun, freedom, love |
| L05 | looks | positive | 231 of 987 | 19 of 20 | graphics, beautiful, scenery |
| L06 | story and ending | positive | 121 of 987 | 13 of 20 | story, ending near good, great |
| L07 | caves and exploring | positive | 347 of 987 | counts mentions, praise not separated | explore, cave |
| L08 | crafting, bag and book | positive | 218 of 987 | counts mentions, praise not separated | craft, inventory, bag |
| L09 | price | positive | 155 of 987 | 15 of 20 | price, cheap, worth, sale |
| L10 | makers and updates | positive | 196 of 987 | 15 of 20 | devs, update, patch |
| L11 | felling trees | positive | 123 of 987 | 19 of 20 speak of it | chop trees, lumberjack |
| L12 | sound and music | positive | 146 of 987 | 19 of 20 speak of it | sound, audio, music |
| L13 | dark humour: eating cannibals, forgetting the son | positive | 161 of 987 | 11 of 20 | eat cannibals, forgot son, Timmy |
| L14 | memories, played over years | positive | 49 of 987 | 9 of 20 | memories, childhood, years later |
| S01 | no store for everything | negative | 18 of 1000 | 12 of 18, all read | chest, storage, cabinet, cupboard |

Shares by year (09-1, 09-2, 09-8, 09-17) use the same lists, split by the date of the review. Hours in 00 and 09 are the hours at the time of writing, as Steam gives them.

List S01 (no chest that takes everything) was added in the first repair, 2026-12-29: 18 of 1,000 negative reviews hold one of its words, all 18 were read, 12 of them miss such a store (N45, N194, N540, N545, N560, N752, N758, N773, N778, N837, N941, N964). It was run with `gm reviews 087`, not with `count.py`.

### Full patterns

```
S01  \bchests?\b|storage|cabinet|cupboard|\bbox(es)?\b[^.]{0,30}stor|stor\w+[^.]{0,30}box|储物|储存|шкаф|хранилищ|収納|창고|cofre|sandık
D01  overwhelm(ed|ing (amount|number|horde))|relentless|(constant|endless|never.?ending|continu\w+|non-?stop)\w*( \w+){0,4} (attack|raid|enem|cannibal|mutant|wave|fight|harass)|(cannibal|mutant|enem|savage|native)\w*( \w+){0,6} (constantly|every (day|night|few|couple|time|\d+)|non-?stop|over and over|again and again|all the time|nonstop|keep (com|attack|spawn))|(野人|怪)\S{0,15}(骚扰|拆家|围|一波|一群|越来越多|刷新太)|(骚扰|一波)\S{0,8}(野人|怪)|(yamyam|yerli)\w*[^.]{0,30}(sürekli|durmadan|her (gün|gece)|bitm)|(caníbal|canibal)\S*[^.]{0,40}(toda|cada|sempre|siempre|a cada)|(Kannibal|Mutant)\w*[^.]{0,40}(ständig|dauernd|jede[nr]? (Tag|Nacht)|alle)|(식인종|원주민)[^.]{0,20}(계속|매일|끝없)|(каннибал|абориг|туземц|мутант|дикар)\w*[^.]{0,40}(кажд\w+ (день|ноч|\d)|бесконеч|постоянн|без конца)|swarm|constant(ly)? (attack|be(ing)? attacked|raid|harass)|(attack|raid|spawn)\w* (you )?(constantly|every (few|couple|\d+|day|night|single))|every (day|night) (you|they|the)|non-?stop (attack|enem)|too many (enem|cannibal|mutant)|endless(ly)? (spawn|wave|horde|enem)|infinite(ly)? spawn|spawn(s|ing)? (rate|too)|постоянн\w+ (напада|рейд|спавн|прихо|атак)|спавн\w* (бесконеч|постоян)|бесконечн\w+ (напад|туземц|абориг|каннибал|спавн|враг)|толп(ы|ами|а) (абориг|каннибал|туземц|мутант)|野人(太多|不停|一直|老|总是|无限|不断)|(不断|一直|无限|老是|总)\S{0,4}(刷|来|攻击)\S{0,4}野人|sürekli (saldır|gel|yamyam)|toda hora|o tempo todo|atacan? (constant|todo)|ständig (angegriff|Gegner|neue Gegner|spawn)
D02  (no|little|isn.t (any|a|really)|zero|any real|not much) (real |actual )?(point|reason|need|purpose|incentive)( \w+){0,3} (build|base)|(build|base)\w*( \w+){0,5} (pointless|useless|worthless|unnecessary|waste of time|irrelevant|meaningless)|(pointless|useless|worthless)( \w+){0,5} (base|build)|(destroy|break|tear|wreck|smash|demolish)\w*( \w+){0,5} (base|house|wall|building|structure|cabin)|(строи|баз|постро|дом)\w*[^.]{0,40}(бессмысл|бесполез|не нужн|незачем|нет смысла|смысла нет)|(бессмысл|бесполез|нет смысла|смысл)[^.]{0,30}(строи|баз|постро)|(слома|снес|разруш|разнес)\w*[^.]{0,30}(баз|дом|постро)|(拆|毁)\S{0,4}(家|房|建筑|基地)|(建|造)\S{0,12}(没有?意义|没用|无用)|(base|ev|üs)\S*[^.]{0,30}(yıkı|gereksiz|yok edi|parçala)|(base|construir|construção)[^.]{0,40}(inútil|destru|não serve|no sirve)
D03  \bcaves?\b[^.]{0,80}(dark|maze|confus|lost|boring|same|repetit|tedious|annoy|can.t see|too many|hate)|(dark|maze|confus|lost|boring|same|repetit|tedious|annoy|can.t see|too many|hate)[^.]{0,60}\bcaves?\b|the caves?\W{0,3}(simulator|instead)|called .{0,8}caves?|пещер\w*[^.]{0,60}(темн|скучн|однообраз|одинаков|лабиринт|душн|заблуд|ничего не вид)|(темн|скучн|однообраз|одинаков|лабиринт|душн|заблуд)[^.]{0,40}пещер|(洞|山洞|洞穴)\S{0,30}(黑|暗|迷路|一样|重复|无聊|恶心)|(黑|暗|迷路)\S{0,20}(洞)|mağara\w*[^.]{0,60}(karanlık|sıkıcı|kaybol|aynı)|cavern?as?[^.]{0,60}(escur|oscur|perd|igual|repetit|chat)|höhle\w*[^.]{0,60}(dunkel|langweil|gleich|verwinkel)|동굴[^.]{0,30}(어두|안보|똑같|길)
D04  no (tutorial|guid|direction|instruction|explan|clue|hint|idea what|indication)|(don.t|didn.t|doesn.t|never|not) (tell|explain|know what to|give you any)|(look|search|google|check)\w* (\w+ ){0,4}(online|up|wiki|guide|internet|youtube)|\bwiki\b|walkthrough|нет (обучени|подсказ|туториал|гайд)|без (гайд|подсказ|вики)|непонятно (что|куда|зачем|где)|не понима\w+,? (что|куда)|обучени|(看|查|没有?|没)\S{0,3}(攻略|引导|教程|提示|指引)|(öğretici|rehber|ne yapacağ|yönlendir)|(tutorial|sem saber|no sabes|não sabe)|(튜토리얼|공략)|(Anleitung|keine Ahnung|Tutorial)
D05  \bbugs?\b|buggy|glitch|crash|freez|\bбаг(и|ов|а|ом|ами|ах|аный|аная|ану\w+|ов\w+|у|ую|нут\w*)?\b|вылет|забаг|краш|\bбагн|(卡死|闪退|崩溃|穿模|bug|卡bug|BUG)|\bbug(lar\w*|lı\w*|a|u|ı|dan|da)?\b|çök(me|tü|üy|er)|dondu|bugado|trava|Fehler|abst[üu]rz|(버그|튕)
D06  (lost|lose|losing|gone|wiped?|delet\w+|corrupt\w*|erase\w*|disappear\w*|reset\w*|missing)[^.]{0,50}(save|progress|items|inventory|gear|stuff|everything|world|map)|(save|progress|inventory|items)[^.]{0,40}(lost|gone|wiped|delet|corrupt|erase|disappear|reset|vanish)|no auto-?save|(сохран|сейв|прогресс|вещи|инвентар)\w*[^.]{0,40}(пропа|слет|удал|потер|исчез|сброс|не сохран|нет)|(пропа|слет|удали|потеря|исчез)\w*[^.]{0,30}(сохран|сейв|прогресс|вещи)|(存档|装备|东西|道具)\S{0,12}(没了|丢|消失|坏|没有了)|(kayıt|kayd|save|eşya)\S*[^.]{0,30}(silin|gitti|kaybol|yok)|(save|progresso|itens|partida)[^.]{0,30}(perd|sumi|apag|borr)|(Speicher|Spielst|Inventar)[^.]{0,30}(weg|verlor|gelösch)|세이브[^.]{0,20}(날|없)
D07  cheater|hacker|modder|griefer|griefing|\btroll|\bkick(ed|s|ing)?\b|\bbann?ed\b|\bban(s|ned)? (me|you)|toxic|читер|чит(ы|ов|ами)\b|кикa?(ну|ают|ают)|\bкик(а|н|ai)|\bбан(ят|ит|ну|или)?\b|токсич|(开挂|外挂|挂逼|挂狗|挂壁|踢|脚本)|hile(ci|li)|hackers?\b|banea|expuls|expulsa
D08  desync|disconnect|(can.?t|cannot|couldn.t|unable to|won.t let|not) (\w+ ){0,3}(join|connect|host|play together|play with)|connection (issue|problem|error|lost)|(server|multiplayer|co-?op)[^.]{0,40}(broken|crash|lag|issue|bug|problem|unplayable|doesn.t work|not work)|\blag|рассинхрон|(коопе?ратив|кооп|мультиплеер|сервер|сетев)\w*[^.]{0,50}(баг|лаг|вылет|не работ|криво|ужас|проблем)|(连不上|联机\S{0,12}(不|卡|掉|延迟|失败|断)|掉线|断线|服务器)|(sunucu|bağlan|çok oyunculu|multiplayer)[^.]{0,40}(sorun|hata|kop|atıyor|girem|olmuyor|lag)|(servidor|conex|multijogador|multiplayer)[^.]{0,40}(cai|erro|lag|bug|desconect|problema)|(verbind|server|multiplayer)[^.]{0,40}(problem|abbr|lag|nicht)|(서버|멀티|접속)[^.]{0,20}(안|끊|렉|문제)
D09  unfinished|half-?(finished|baked|assed)|never (be )?(finish|left early)|still (in )?(alpha|beta|early access)|early access (hell|forever)|abandon|(slow|no|lack of|few) (progress|updates?|development)|(dead|abandoned) game|cash grab|not (a )?(finished|complete|ready)|incomplete|недодел|сыр(ая|ой|ое|ую)|заброс|не (до|за)конч|вечн\w+ (альф|ранн)|альф(а|е|ы)\b[^.]{0,30}(год|лет)|半成品|未完成|烂尾|弃坑|不更新|更新(太|慢|很慢)|yarım|bitme(miş|di|yen)|tamamlanma|erken erişim|inacabad|abandonad|sin terminar|unfertig|halbfertig|미완성
D10  boring|repetit|nothing (else |more |new |really |left )?to do|(gets?|got|became|become) (old|stale|dull|tedious)|tedious|monoton|empty|скучн|однообраз|надоеда|надоел|нечего делать|пуст(ой|ая|ота|о)\b|уныл|(无聊|重复|没意思|没什么可玩|枯燥|空洞|乏味)|sıkıcı|sıkıl|boş|(chato|entediante|repetitiv|aburrid|enjoa|vazio)|langweil|eintönig|(지루|재미없|노잼|할게 없)
D11  (combat|fight(ing)?|melee|hit ?box\w*|hit detection)[^.]{0,60}(clunk|bad|terrib|awful|horrib|janky?|boring|awkward|stiff|poor|suck|trash|broken|simple|weak|unfair|worst|tedious|repetit|annoy|off\b)|(clunk\w*|bad|terrib\w*|awful|horrib\w*|jank\w*|awkward|stiff|poor)[^.]{0,20}(combat|fight|melee|hit ?box)|(bullet|damage|hp|hit)[ -]?spong|(боев|бой|боёв|хитбокс|драк)\w*[^.]{0,50}(крив|плох|ужас|убог|скучн|неуклюж|слом|никак|отврат|говн)|(战斗|打击感|手感)\S{0,15}(差|烂|垃圾|僵|没有|糟|奇怪|无聊)|(dövüş|savaş|vuruş)[^.]{0,40}(kötü|rezalet|berbat|sıkıcı)|combate[^.]{0,40}(ruim|horr|malo|torpe|péssim|chato|raro)|Kampf\w*[^.]{0,40}(schlecht|klobig|hakel|langweil|ungenau)
D12  \bgrind|(chop\w*|cut\w*)[^.]{0,30}(tree|wood|log)s?[^.]{0,40}(hour|bor|tedious|all day|over and over|again|forever|simulator)|lumber ?jack|(carry|hold|only)[^.]{0,20}(two|2|ten|10|5|five|4|four)[^.]{0,12}(log|stick|rock|stone)|too many (log|resource|stick|material)|(so|too) much (wood|material|resource|log)|гринд|дровосек|лесоруб|(таска|носи)\w*[^.]{0,30}бр[её]в|(砍树|砍木头|伐木|搬木头|木头|原木|树枝)\S{0,25}(累|慢|无聊|太|肝|次|只能|麻烦|模拟)|肝|odun|ağaç kes|(madeira|troncos?|lenha|árvores?)[^.]{0,40}(horas|muit|demora|chat|toda)|Holz\w*[^.]{0,30}(stund|langweil|ewig)|노가다|벌목
D13  (inventory|interface|\bUI\b|menu|controls?|key ?bind\w*|crafting (system|menu))[^.]{0,60}(clunk|bad|terrib|awful|horrib|annoy|confus|mess|suck|poor|frustrat|clutter|unintuit|counter|tedious|worst|chore|cumbersome|trash|pain|limited|weird|stupid)|(clunk\w*|bad|terrib\w*|awful|horrib\w*|annoying|confusing|poor|unintuitive|worst)[^.]{0,20}(inventory|interface|\bUI\b|menu|controls|key ?bind)|(can.?t|cannot|unable to|no way to|not) (re)?(bind|map|change)[^.]{0,20}(key|button|mouse|control)|rebind|(инвентар|интерфейс|управлен|назначени)\w*[^.]{0,50}(неудоб|крив|ужас|убог|плох|отврат|кошмар|бесит|нельзя|сбрас)|(неудоб|крив|ужас|убог)\w*[^.]{0,20}(инвентар|интерфейс|управлен)|(背包|操作|界面|按键|键位|合成|UI)\S{0,20}(麻烦|烂|差|反人类|难用|垃圾|不能|不便|繁琐|傻|奇怪|不方便)|(envanter|kontrol|arayüz|tuş)[^.]{0,40}(kötü|berbat|karışık|zor|rezalet|saçma)|(inventário|inventario|controles?|interface)[^.]{0,40}(ruim|horr|confus|mal|péssim)|(Inventar|Steuerung|Menü)[^.]{0,40}(schlecht|umständ|unübersicht|hakel|katastroph|furchtbar)
D14  optimi[sz]|\bfps\b|frame ?(rate|drop|s\b)|stutter|low[- ]end|performance (issue|is|was|problem|suck|terrib|bad)|runs? (like|terrib|bad|poor)|оптимиз|фпс|тормоз|фриз|(优化|帧数|掉帧|卡顿|帧)|optimiz|kasıyor|kasma|donma|ruckel|(최적화|프레임|렉)
D15  (too|so|very|way too|really|pretty|extremely) easy|no (real )?(challenge|threat|consequence|stakes|danger)|not (a )?(challeng|hard|difficult)|(respawn|suitcase|snack|soda|food|water|candy)[^.]{0,50}(abundan|plenty|everywhere|unlimited|infinite|endless|too (much|many)|respawn)|never (hungry|starv|run out)|слишком (легк|прост)|очень легк|(нет|никак)\w* (сложност|челлендж|выживан)|чемодан\w*[^.]{0,40}(респ|спавн|бескон|восстан)|(太简单|没难度|没有难度|毫无难度|资源\S{0,6}(刷新|无限|多)|太容易)|çok kolay|(muito|demasiado|muy) (fácil)|zu (einfach|leicht)|너무 쉬
D16  (story|plot|ending|narrative|lore|boss)[^.]{0,70}(bad|terrib|awful|weak|disappoint|suck|stupid|dumb|nonsens|no sense|non-?exist|thin|lame|boring|pointless|anticlimac|underwhelm|unsatisf|trash|confus|poor|worst|meh|joke|lacking|rushed)|(no|bad|weak|terrible|stupid|disappointing|awful|poor|barely any|lack of) (real |actual )?(story|plot|ending|narrative)|(сюжет|концовк|финал|босс)\w*[^.]{0,50}(нет|слаб|бред|плох|разочар|ужас|тупо|скучн|убог|никак|отсутств|говн)|(нет|слаб|туп|бред)\w*[^.]{0,15}(сюжет|концовк)|(剧情|结局|故事|boss|BOSS)\S{0,20}(烂|差|无聊|没|垃圾|失望|莫名|短|傻)|(hikaye|senaryo|son\b|final)[^.]{0,40}(kötü|yok|saçma|zayıf|berbat|sıkıcı|rezalet|boş)|(história|historia|final)[^.]{0,40}(ruim|fraca|mal|decep|horr|pobre|no tiene|não tem|péssim)|(Story|Geschichte|Ende)[^.]{0,40}(schlecht|schwach|enttäusch|langweil|fehl|keine|dünn)|(스토리|엔딩)[^.]{0,20}(별로|없|허무|망|노잼)
D17  (die|died|dying|death|dead|respawn\w*|killed)[^.]{0,80}(plane|lose (all|every|your)|lost (all|every|my)|start over|all (my|your) (items|stuff|gear)|walk (all the way )?back|run back|over again|spawn point|from scratch)|(умр|умер|смерт|сдох|респ|возрод)\w*[^.]{0,60}(самол|вещ|заново|снова|сначала|бежать|потеря)|(死|复活)\S{0,20}(飞机|重新|东西|装备|没了|跑)|(öl|doğ)\S*[^.]{0,40}(uçak|eşya|baştan)|(morr|morir|muere|renac)\w*[^.]{0,60}(avi[ãó]|perd|itens|começ|empez)|(stirb|tot|Tod|respawn)\w*[^.]{0,50}(Flugzeug|verlier|neu|alles|zurück)
D18  \bVR\b|oculus|\bvive\b|valve index|\bquest [23]
D19  overpriced|not worth (the |its |full |that |\$|\d|this )?(price|money|\$|£|€|\d)|waste of (your |my )?money|(want|wish|get|give|asked?|need)( \w+){0,3} (a |my )?(refund|money back)|(цен|денег|рубл|деньги)\w*[^.]{0,30}(не сто|завыш|верн|жал|зр|возв)|не стоит (своих |этих |тех )?ден|(涨价|不值|太贵|退钱)|(paraya|fiyat)[^.]{0,30}(değmez|pahalı|yazık|zam)|para iadesi|(não vale|no vale|reembols|dinero|dinheiro)|nicht wert|Geld zurück|환불|돈 ?아까
D20  motion sick|nausea|nauseous|\bdizz|headache|eye ?strain|sick to my stomach|hurts? my eyes|укачи|тошн|голова (бол|круж)|(晕|头晕|3D眩晕|恶心想吐|眼睛)|mide bulan|baş (ağr|dön)|(náusea|enjoo|enjoad|mareo|marea)|(Übelkeit|Kopfschmerz|übel)|멀미|酔
L01  friend|co-?op|multiplayer|\bbuddy|\bbuddies|together|друз|друг(ом|а|у)\b|кооп|мультипле|(朋友|联机|基友|兄弟|一起玩|多人|小伙伴)|arkada[şs]|(amigo|multijog|multijug)|(Freund|Kumpel|zusammen)|(친구|멀티|같이)|(フレンド|友達|マルチ)|znajom|kolega|kumpel|ami(s|e)?\b
L02  atmospher|scar(y|ed|es|iest)|terrify|horror|creepy|immers|\bfear|spook|tense|tension|атмосфер|страш|жутк|пуга|хоррор|(恐怖|吓|氛围|害怕|惊悚|刺激)|(korku|korkun|atmosfer)|(terror|medo|susto|atmosfera|miedo|ambienta)|(Atmosph|gruselig|Horror|Angst)|(공포|무서|분위기)|(怖|ホラー|雰囲気)|(ambiance|peur|angoiss)|klimat|strasz
L03  \bA\.?I\b[^.]{0,80}(good|great|amaz|smart|intel|impress|incred|best|unique|interest|realis|fantas|love|awesome|clever|unpredict|excell|dynamic|insane|scary|brill|cool)|(smart|intelligent|impressive|clever|unpredictable|realistic|amazing|great|good|best|incredible)[^.]{0,30}(\bA\.?I\b|enem|cannibal)|(watch|observ|stalk|stud(y|ied))\w* you|(\bИИ\b|интеллект|поведени)[^.]{0,60}(хорош|отличн|умн|интерес|лучш|непредсказ|прораб|крут|реалист|неплох)|(AI|ai|智能|智商|行为)\S{0,25}(高|好|聪明|真实|不错|优秀|出色|强)|野人\S{0,20}(聪明|智商|观察|会躲|会爬|真实)|yapay zeka|(\bIA\b|inteligencia artificial|inteligência artificial)[^.]{0,50}(bo[am]|bem|ótim|excel|incr|bueno|buena|inteligent|melhor)|\bKI\b[^.]{0,50}(gut|intelligent|beste|schlau|super|ausgereift)|인공지능|AI[^.]{0,15}(좋|똑똑|뛰어)
L04  (build|base|treehouse|tree ?house|fort(ress)?|construct)\w*[^.]{0,60}(fun|great|good|love|amaz|awesome|enjoy|best|free|creativ|cool|satisf|unique|fantastic|whatever|anything|excellent|nice)|(fun|great|good|love|amaz\w*|awesome|enjoy\w*|best|creative)[^.]{0,30}(build|base|fort)|(строит|постро|баз)\w*[^.]{0,50}(интерес|круто|хорош|отличн|свобод|фантаз|нрав|прикольн|разнообраз|любой|удоб|классн|лучш)|(建筑|建造|盖房|造房|建家|基地|房子)\S{0,25}(自由|好|有趣|乐趣|多|不错|丰富|喜欢|成就)|(ev|base|inşa|yapı)\w*[^.]{0,40}(güzel|eğlenc|özgür|zevk|harika|iyi)|(constru|base)\w*[^.]{0,50}(bo[am]|divert|legal|incr|liberdade|libertad|criativ|bueno|genial|excel|ótim)|(bau|Basis)\w*[^.]{0,50}(spaß|gut|toll|frei|super|genial|kreativ)|(건축|건설|집)[^.]{0,20}(재밌|재미|자유|좋)
L05  graphic|visual|beautiful|gorgeous|stunning|scenery|landscape|графи|красив|пейзаж|(画面|画质|风景|美术|建模)|grafik|(gráfico|visuai|paisag|paisaj|bonito)|(Grafik|wunderschön|schön)|(그래픽|풍경)|(グラフィック|綺麗)|graphis
L06  (story|plot|ending|lore|narrative|twist|mystery)[^.]{0,60}(good|great|amaz|interest|love|awesome|fantas|intrig|best|incred|cool|surpris|nice|excell|deep|well|compel|engag|enjoy|unique|mind)|(good|great|amaz\w*|interest\w*|love|awesome|fantastic|intriguing|best|incredible|cool|nice|excellent|deep)[^.]{0,20}(story|plot|ending|lore|narrative)|(сюжет|концовк|истори|лор)\w*[^.]{0,50}(интерес|хорош|отличн|круто|захват|неплох|удив|глубок|классн|шикар|лучш)|(интерес|хорош|отличн|крут|захват|неплох|глубок|классн|шикарн)\w*[^.]{0,15}(сюжет|концовк|истори|лор)|(剧情|结局|故事|主线)\S{0,25}(好|不错|棒|精彩|丰富|感动|震撼|有趣|深|反转|吸引|优秀)|(hikaye|senaryo|son)\S*[^.]{0,40}(güzel|iyi|harika|etkileyici|mükemmel|ilginç|sürükleyici|efsane)|(história|historia|final|enredo|trama)[^.]{0,40}(bo[am]|ótim|incr|interess|interes|buena|genial|excel|legal|foda|brutal)|(Story|Geschichte|Ende)[^.]{0,40}(gut|toll|spannend|super|genial|interess|klasse)|(스토리|엔딩)[^.]{0,20}(좋|재밌|탄탄|충격|훌륭)
L07  explor|\bcaves?\b|пещер|исследова|(洞穴|山洞|地洞|探索|探险|探洞)|mağara|keşf|(caverna|cueva|explora)|(Höhle|erkund|erforsch)|(동굴|탐험)|(洞窟|探検|探索)|grotte|jaski|jesky
L08  craft|inventor|крафт|инвентар|(合成|制作|背包|手册)|envanter|(inventário|inventario|crafte)|(제작|인벤|조합)|(クラフト|インベント)
L09  \bprice|cheap|worth (the|every|it|your|buying)|on sale|discount|цен(а|у|е|ы|ник)\b|скидк|дешев|дёшев|(价格|便宜|打折|值得|性价比|史低|折扣)|(fiyat|indirim|ucuz|parasını)|(preço|barat|promoção|vale a pena|precio|oferta|vale la pena|rebaja)|(Preis|Sale|lohnt|günstig|Geld wert)|(가격|세일|할인)|(価格|セール|安い)
L10  \bdevs?\b|developer|updat|patch|разработчик|обновлен|патч|(制作组|开发|更新|作者|工作室)|(yapımcı|güncelle|geliştirici)|(desenvolvedor|atualiza|actualiz|desarrollador)|(Entwickler|Updates?)|(업데이트|개발)|(アップデート|開発)|vývoj|twórc
L11  (chop|cut|fell)\w*[^.]{0,20}(tree|wood)|lumber ?jack|(руб|сруб|вырубк|валить)\w*[^.]{0,20}(дерев|лес)|дровосек|лесоруб|(砍树|伐木|砍木|砍倒)|ağaç(lar)? ?\w* ?kes|odun|(cort|derrub|tal(ar|ando))\w*[^.]{0,20}([áa]rvor|[áa]rbol|madeira)|(B[äa]um\w*[^.]{0,25}(f[äa]ll|hack)|Holzf)|(벌목|나무)[^.]{0,8}(베|자르|캐)?|(木|樹)を?(切|伐)
L12  \bsounds?\b|\baudio\b|music|soundtrack|звук|музык|озвуч|саунд|(音效|音乐|配乐|BGM|bgm|声音)|\bses(ler|i|leri)?\b|müzik|(\bsom\b|sonido|música|trilha sonora|áudio)|(Sound|Musik|Geräusch)|(사운드|소리|음악|브금)|(音楽|サウンド|音が)
L13  (eat|ate|cook|roast|taste)\w*[^.]{0,30}(cannibal|human|people|leg|arm|corpse|bod(y|ies)|flesh|native)|(forg[eo]t\w*|what|who.?s|still haven.t|never found|nobody cares)[^.]{0,30}(son\b|timmy|kid|child)|(ел|съе|жар|жр|ешь|кушa?)\w*[^.]{0,30}(абориг|каннибал|туземц|ног|рук|людей|челов)|(забы|какой|что за|причем)\w*[^.]{0,20}(сын|тимми)|(吃|烤|炖)\S{0,8}(野人|人肉|人腿|腿|手臂)|(儿子|孩子)\S{0,12}(忘|不存在|是谁|算了|什么|谁)|什么儿子|(忘|找)\S{0,8}儿子|(yamyam|insan)[^.]{0,30}(ye(dim|me|di|r)|pişir)|oğl(um|un)[^.]{0,20}(unut|kim|ney)|(com[ei]|asar|assar)[^.]{0,30}(can[ií]ba|perna|pierna|bra[çz]o|human)|(filho|hijo)[^.]{0,25}(esque|olvid|quem|qu[eé]|foda)|(Kannibal|Mensch)[^.]{0,30}(ess|gegess|grill)|(식인종|사람)[^.]{0,15}(먹|구워)|(아들)[^.]{0,15}(누구|까먹|잊)
L14  \bmemories\b|good memory|nostalg|childhood|years later|good old|ностальг|детств|воспомин|спустя .{0,10}лет|вспомин|(回忆|怀念|当年|那时候|多年|青春|童年|小时候|曾经)|(\banı(lar)?\b|çocuklu|yıllar|nostalji)|(boas? memórias?|nostalg|infância|infancia|recuerd|lembran)|(Erinnerung|damals|Kindheit)|(추억|옛날|예전)|(思い出|懐かし)
```

### Names of other games (figures in 10)

Two patterns also catch other things, which were taken out by reading: Stranded Deep 8 hits, 5 meant the game; Raft 11 hits, 5 meant the game, and one more review (P733) names it without a space before it.

```
Sons of the Forest  sons? of the forest|\bsotf\b|森林之子|сын\w* леса
Green Hell  green ?hell|绿色地狱
Valheim  valheim|英灵神殿|вальхейм
Subnautica  subnautica|深海迷航|сабнавтик
7 Days to Die  7 ?days|7dtd|7 ?d2d|七日杀|7日杀|7 дней|7 ways to die|seven days
The Long Dark  long dark|漫漫长夜
ARK  \bark\b|方舟
Rust  \brust\b|腐蚀|раст[еа]?\b
Minecraft  minecraft|我的世界|майнкрафт|マイクラ|마인크래프트|\bMC\b
Stranded Deep  stranded deep|荒岛求生|深海搁浅
Don't Starve  don.?t starve|饥荒|飢荒
Raft  \braft\b
```

## Where sources disagree

| Matter | Accounts | What the manual does |
|---|---|---|
| Day of the worm | about 30 (P598), 40 (N291), only after the ending (P627, P628); "past day 20" in P477 names no worm | gives all three |
| Number of cannibals' attacks | constant for many (N138, N875); one saw none for over 20 days (N275) | explains by place, size of base and version (guess) |
| Size of the team | 4 at the start (P773, P949, N276); 2, later 15 to 17 (P107) | gives both |
| Whether effigies help | they frighten (news); they draw (N635, N786) | gives both |
| Enemies in peaceful mode | in the caves (P456, P493); none but the boss (N965) | gives both |
| Changing the difficulty | not possible after the start (P722, N686); by typed console yes (P493) | gives both |
| Whether sleepers are attacked | no (N357, 2018; N965, 2026); in early versions yes (P37, 2014; P119, 2015) | takes the later ones as the rule |
| What a garden yields | plenty, seeds come back (P436); nothing comes back (N682); nearly useless (N773) | gives all three |
| Joining a running game | friends: not possible (N736, N905), mostly not after a drop (N412), possible (N338, N832, N995); strangers in public rooms: yes (P139 of 2016, N360 of 2018, N475 of 2020, N782 of 2024) | gives both |
| Where the bars stand | bottom right (P463, 2020); health at the bottom left (P265, 2017) | gives both |
| Relighting a torch | needs new cloth each time (P282, N502); not if it is put out in time (P578) | gives both |
| Damage between friends | cannot be switched off (N837); can (P674) | gives both |
| Lizard skins | can be stored nowhere (N560); the makers built a skin rack for them (news, 2016-08-04) | follows the makers |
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
| Length of a day in minutes; length of the waiting time between two sleeps; time a plant needs | reviews and posts, "minutes" near "day" and "night" |
| 19 of 45 achievements with shares; 10 of them neither named nor told of | achievements page (cut), reviews |
| Which number belongs to which cave (hints only for 2, 4, 6 and 7, see 02) | reviews, posts |
| Costs of most buildings; amounts for the warm suit, bone arrows, incendiary spear, spear bag; how much most stores hold | reviews, posts |
| Full list of gamepad buttons | reviews, posts, store page |
| Composer of the music | reviews, posts, search 7 |
| Text of any press review | search 2 and 6 |
| Official names of most caves, of the doctor's first name beyond players' accounts | reviews |
| More than 16 pictures | only the store pictures were saved; see `images/index.md` |
