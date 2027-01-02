# P.T. (Silent Hills): sources

**Every address on this page was read on 2026-12-25.** Pages were fetched with the team's tool (one request a second, robots.txt obeyed, no sign-ins). P.T. is not on Steam, so no store page, patch notes or achievement data of its own exist. The web search budget shared by the whole team ran out during the work; later pages were reached by links and known addresses.

## Player texts and ratings read

| Source | Address | Read | Used for |
|---|---|---|---|
| Metacritic user reviews | https://www.metacritic.com/game/pt/user-reviews/?platform=playstation-4 and https://www.metacritic.com/game/pt/ | 56 written, 50 on the page, 4 of them hidden as spoilers: **46 read**. User score 8.8 from 434 ratings (376 positive, 33 mixed, 25 negative), no critic score | 00, 08, 09 |
| AVForums thread (UK, 2014-2015), pages 1-8 | https://www.avforums.com/threads/p-t-silent-hill-playable-teaser.1898454/ (and /page-2 to /page-8) | **200 posts**, about 100 with an opinion, about 45 people | 06, 08, 09 |
| Quarter to Three thread (2014-2015) | https://forum.quartertothree.com/t/silent-hills-from-kijima-and-del-toro-announced-in-pt-demo-for-ps4/75350 (and ?page=2) | **30 posts**, about 11 opinions; also quotes the Konami questions and answers of April 2015 (licence and distribution period) | 03, 08, 09 |
| Player blog with comments | http://www.megabearsfan.net/post/2014/09/01/Silent-Hills-PT-demo-impressions.aspx | 1 text and 2 comments | 08, 09 |
| TweakTown news | https://www.tweaktown.com/news/39721/silent-hills-has-the-potential-to-be-one-of-the-best-horror-games-ever/index.html | 1 player comment quoted there (surround sound) | 06 |
| Steam reviews of two later games, collected for manuals 043 and 044 | apps 594330 (Visage) and 1670870 (MADiSON) | 222 of 1,996 collected Visage and 41 of 1,464 collected MADiSON reviews name P.T. or Silent Hills (word search of the full texts for "P.T.", "PT", "playable teaser", "Silent Hills"; about 210 and 40 of them name P.T. itself); **the passages about P.T. in the 152 English ones read** | 08, 09, 10 |
| RAWG | https://rawg.io/games/pt | 246 star ratings (157 / 53 / 16 / 20), no texts used | 00, 08 |
| Backloggd | https://backloggd.com/games/pt/ | average 4.2 of 5 from about 9,200 ratings; review texts closed to programs | 00, 08 |

## Encyclopedias, fan archive, guides

| Address | What came from it |
|---|---|
| https://en.wikipedia.org/wiki/P.T._(video_game) | dates, makers, engine, price, downloads, removal, awards, fan remakes, PC port, hacked scenes, meaning of "7780s", influence |
| https://en.wikipedia.org/wiki/Silent_Hills | development 2012-2015, cancellation statement, downloads by 1 September 2014, petition |
| https://ja.wikipedia.org/wiki/P.T._(%E3%83%9B%E3%83%A9%E3%83%BC%E3%82%B2%E3%83%BC%E3%83%A0) | Japanese release date, aims of the makers (30 frames a second on purpose, fear without fights, episodes) |
| https://silenthillmemories.net/silent_hills/pt_walkthrough_en.htm | order of events, puzzles, photo pieces |
| https://www.silenthillmemories.net/silent_hills/pt_script_en.htm | all spoken and written texts |
| https://www.silenthillmemories.net/silent_hills/trivia_en.htm | meaning of numbers and names, links to other works |
| https://www.silenthillmemories.net/silent_hills/soundtrack_en.htm | track list and lengths |
| https://www.silenthillmemories.net/silent_hills/info_en.htm | credits (about 24 names) |
| https://www.silenthillmemories.net/silent_hills/screens_en.htm, /arts_en.htm, /videos_en.htm | pictures and films |
| https://www.silenthillmemories.net/silent_hills/2014.09.26_kojimas_terrifying_world_of_the_unknown_en.html | interview with Kojima at Tokyo Game Show 2014 (from The Japan Times) |
| https://www.silenthillmemories.net/silent_hills/2014.10.31_pt_on_ps4_survival_tips_en.html | PlayStation Blog survival tips and the clue poem in order |
| https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/PT | frame rate, store picture and text, loading symbol, references, the "look behind you" trap of loops 7 and 8, readings of the story |
| https://www.gamesradar.com/pt-silent-hills-demo-walkthrough-guide/ (pages 1-5) | step by step walkthrough, pictures |
| https://primagames.com/news/silent-hills-pt-complete-guide-and-walkthrough | walkthrough with its loop numbers, standing still against the music |
| https://allthings.how/?p=250296 | guide of 2026 (PC port), what being caught costs |

## The PC port's open source files (the inner rules; facts only, no code copied)

Project page https://github.com/LoreanXavier/pt-pc (README: what the port adds, which versions, how bugs are reported) and https://github.com/LoreanXavier/pt-pc/issues. Raw files under https://raw.githubusercontent.com/LoreanXavier/pt-pc/main/ :

| File | What came from it |
|---|---|
| docs/lua_api.md, docs/modding.md, docs/formats/voice.md | how the game's scripts and voice recognition work |
| src/game/nazo.h, nazo.cpp | the five built-in riddles and their exact rules (10 steps, the word "Jack", 15 seconds still) |
| src/game/floor_level.h, floor_level.cpp | order of the loops and what each sets up |
| src/game/game_objects.h, game_objects.cpp | behaviour and positions of Lisa, fridge, other moving things |
| src/game/player.h, player_animation.h, parameters.h, game.h | walking speeds, view angle, zoom, flashlight, limits |
| src/game/archive.h, archive.cpp | museum list: cutscenes, sounds, music, models |
| src/game/ui/pc_settings.h, pc_settings.cpp, src/engine/core/localized_text.h | loop names, port options |
| src/game/sound_captions.cpp, tests/sound_captions_test.cpp | list of sounds with captions |
| tests/gouge_input_test.cpp, tests/peephole_look_test.cpp | input rules of two riddles |
| tools/walkthrough.py and tests/walkthrough/ (start, walk, exit, f005, f030, f050a, f050b, f060, f090, f120, f160, mazeA, mazeB, mazeC, lisa, gameover .txt) | test routes: real positions and triggers in metres |
| CMakeLists.txt | version and build parts |

## Interviews and maker statements

| Address | What came from it |
|---|---|
| https://game.watch.impress.co.jp/docs/news/662173.html (14 August 2014) | Kojima: why a teaser, puzzle meant to take about a week, store picture, staff too scared to test (also a picture at https://game.watch.impress.co.jp/img/gmw/docs/662/173/html/kojima02.jpg.html) |
| https://gameinformer.com/b/news/archive/2014/08/13/kojima-talks-the-silent-hills-reveal-and-how-much-he-wants-to-terrify-you.aspx | expected a week, solved in under a day; quality lowered on purpose |
| https://www.engadget.com/2014/08/13/kojima-discusses-collaboration-with-del-toro-for-silent-hills/ | messages in several languages; no limit on fright |
| https://gameinformer.com/2020/10/14/looking-back-at-pt-kojimas-silent-hills-game-that-never-was | later statements by Kojima, del Toro and Junji Ito; awards; removal |
| https://kotaku.com/hideo-kojima-and-shinji-mikami-talk-horror-games-1641562015 | why a plain hallway; no information on screen (from Famitsu) |
| https://www.pcgamer.com/games/horror/why-a-21-year-old-coder-finally-ported-the-real-p-t-to-pc-that-something-so-influential-could-eventually-become-unplayable-never-sat-right-with-me/ | author of the PC port; "1:1 port" statement; pictures |

## Press, studies and news

| Address | What came from it |
|---|---|
| https://www.gamesradar.com/why-pt-first-real-horror-game-years-and-best-game-ps4 | critic's view, puzzle legend, criticism of the straight path |
| https://www.nme.com/features/the-irrefutable-horror-of-p-t-3229290 | critic's view (2022), pictures |
| https://www.gaming.net/reviews/p-t-review-playstation/ | a scored review (9/10) |
| https://gamedeveloper.com/design/p-t-silent-hills-teaser-game-analysis | design analysis: the L plan, the upper floor |
| https://bfi.org.uk/features/pt-10-years-hideo-kojima-guillermo-del-toros-horror-micro-masterpiece | no screen display, controls, criticism of puzzles |
| https://www.avclub.com/pt-10-year-anniversary-look-behind-you-explained | second news report, Lisa behind you, criticism |
| https://killscreen.com/pt-turns-corner-horror | the corner, steps down, pictures |
| https://www.popmatters.com/the-labyrinths-of-p-t-and-the-shining-2495599794.html and https://popmatters.com/pt-limits-secrets-community-review | comparison with The Shining; strength through limits |
| https://www.denofgeek.com/games/silent-hill-pt-horror-hideo-kojima/ | first start of the game, spread by shared screams, criticism of ghost and puzzles |
| http://www.digitalspy.com/gaming/feature/a591627/is-silent-hills-teaser-pt-the-scariest-game-ever.html | no real failing, puzzle frustration |
| http://www.polygon.com/2014/8/18/6033001/silent-hills-pt-horror-films | familiar home, first person |
| http://www.polygon.com/2014/8/20/6049367/pt-radio-transmissions-translation-silent-hills | translation of the Swedish radio talk |
| http://www.polygon.com/2014/10/3/6904453/p-t-silent-hills-kojima | solving together, shortness |
| http://www.polygon.com/2014/12/22/7435249/polygons-games-of-the-year-2014-10-p-t | place 10 of 2014, criticism |
| http://www.polygon.com/2015/4/8/8373759/silent-hills-pt-p-t-kojima-konami-story-analysis-ps4-playstation-4 | story analysis |
| http://www.polygon.com/2015/5/7/8564283/opinion-konami-pt-removal-just-made-p-t-one-of-the-greatest-games-of-all-time and https://www.polygon.com/2015/5/5/8557807/pt-silent-hills-demo-pulled/ | removal, licences revoked, second-hand consoles |
| https://kotaku.com/the-next-silent-hill-already-has-bonkers-fan-theories-1621737836 and https://kotaku.com/wow-people-are-still-coming-up-with-wild-silent-hills-1637043267 | fan theories |
| https://kotaku.com/konami-sucks-1702695162 and https://kotaku.com/the-10-best-horror-games-1685727700 | criticism of puzzles; place in a best list |
| http://www.slantmagazine.com/features/article/the-25-best-video-games-of-2014/P4 | place 8 of 2014 |
| https://bloody-disgusting.com/news/3324839/fear-awards-best-worst-horror-games-2014/ | reader awards |
| https://gameinformer.com/b/news/archive/2014/08/16/reader-discussion-have-you-finished-the-silent-hills-playable-teaser-p-t.aspx | first rumours about the last riddle |
| https://multiplayer.it/articoli/136201-silent-hills-dentro-la-nebbia.html | first-week preview (Italian), order of the names in the ending |
| https://www.ppe.pl/publicystyka/325236/p-t-jak-demo-stalo-sie-dowodem-ze-wciaz-obawiamy-sie-najbardziej-tego-czego-nie-widac-a-slychac.html | later view (Polish): fear of what is heard, death after obeying the radio |
| https://press-start.gla.ac.uk/press-start/article/view/121 (PDF: https://press-start.gla.ac.uk/index.php/press-start/article/download/121/78) | essay (a Freud reading): familiar and wrong, slow changes |
| https://www.gamesradar.com/uk/latest-pt-hack-reveals-lisas-highly-distressing-offscreen-behavior/ , https://www.gamesradar.com/hidden-pt-files-are-unearthing-what-silent-hills-could-have-been/ , https://www.gamesradar.com/the-latest-pt-hack-lets-you-explore-silent-hills-like-never-before , https://www.gamesradar.com/uk/all-pt-references-metal-gear-solid-5/ | hacked files: hidden behaviour, unused models, street, nods in Metal Gear Solid V |
| https://www.techspot.com/news/83302-modder-escapes-pt-hallway-explore-streets-silent-hill.html , https://kotaku.com/modder-breaks-out-of-pt-and-explores-the-town-of-silent-1840577860 , https://comicbook.com/gaming/news/pt-modder-silent-hill-map/ , https://www.svg.com/180587/the-untold-truth-of-p-t/ | outside map: each corridor its own map, the street and what lies on it |
| https://www.digitaltrends.com/gaming/p-t-hacker-discovers-hidden-lisa-scene/ | how the game is switched; unused body in the bathtub |
| https://www.thegamer.com/silent-hills-hidden-details-ps4/ | hidden details, pictures |
| https://wccftech.com/p-t-native-pc-port-1-0-is-out-now-with-dlss-4-5-frame-generation-ray-tracing-mods-and-more/ , https://korben.info/en/pt-kojima-hallway-native-windows-linux.html , https://mp1st.com/news/p-t-pc-port-developer-steps-back-after-called-fraud-death-threats | PC port of October 2026, its options, its author stepping back; pictures |
| https://wololo.net/2016/04/10/how-to-redownload-p-t-silent-hills/ | that owners could get it back for a time (method not repeated) |

## Similar games (file 10)

| Address | What came from it |
|---|---|
| https://store.steampowered.com/app/594330/Visage/ , /1670870/MADiSON/ , /2653790/The_Exit_8/ , /391720/Layers_of_Fear_2016/ , /418370/Resident_Evil_7_Biohazard/ , /1729740/Luto/ , /692100/Infliction/ , /402020/The_Park/ | review shares, shop text (each under https://store.steampowered.com/app/) |
| https://store.steampowered.com/api/appdetails?appids=NUMBER&cc=us&filters=price_overview (NUMBER = 594330, 1670870, 2653790, 391720, 418370, 1729740, 692100, 402020) | US list prices and sale prices in files 03 and 10 (POOLS from manual 048) |
| https://en.wikipedia.org/wiki/Visage_(video_game) , /Madison_(video_game) , /The_Exit_8 , /Silent_Hill:_The_Short_Message , /Allison_Road , /Allison_Road_(video_game) , /OD_(video_game) | dates, makers, scores, sales, state (each under https://en.wikipedia.org/wiki/) |
| https://gamerant.com/resident-evil-village-silent-hill-similarities-house-beneviento/ | House Beneviento as the closest parallel |
| https://steamcommunity.com/app/594330/reviews/?browsefilter=toprated&filterLanguage=english and /app/594330/negativereviews/?browsefilter=toprated&filterLanguage=english | 16 player reviews of Visage |
| Manuals 043 (Visage), 044 (MADiSON), 048 (POOLS) of this studio | counted player points of these three games, sales figure of Resident Evil 7, Layers of Fear endings |

## Pictures
92 pictures from 18 addresses; the address of every picture stands in `images/index.md`. By source: silenthillmemories.net screens (39), arts (3) and walkthrough (1), GamesRadar walkthrough and articles (28), PC Gamer (4), TheGamer (4), NME (4), Wccftech (3), GAME Watch (2), Kill Screen (2), TechSpot, AV Club (1 each).

## Opened, nothing used
https://www.moddb.com/games/pt and /reviews (no player reviews), https://www.idlethumbs.net/forums/topic/9560-pt-playable-teaser-for-silent-hills/ (posts do not load), hn.algolia.com searches (no comments on the game itself), one review page at backloggd.com (bot check). Wrong Steam numbers tried for file 10 (they show other pages): 1951090, 1040420, 2050650, 1470770.

## Refused, blocked or gone

| Where | Why | What is therefore missing |
|---|---|---|
| gamespot.com, mobygames.com, giantbomb.com, howlongtobeat.com, imdb.com, glitchwave.com | refuse programs or robots rules | more player reviews, full credits, measured play time |
| reddit.com, neogaf.com, gamefaqs.gamespot.com, resetera.com, metafilter.com, senscritique.com, grouvee.com, jeuxvideo.com, backloggd.com review lists, legacy.prod.metacritic.com | refused | the largest player discussions of 2014-2015 |
| forums.guru3d.com, forum.pieandbovril.com, project1999.com, dollars.officialfan.proboards.com, a fextralife forum | refused | more forum opinions |
| tcrf.net | robots rules | a full list of unused content |
| pushsquare.com, arstechnica.com, theverge.com, telegraph.co.uk, wired.com, theguardian.com, rockpapershotgun.com, destructoid.com, dsogaming.com, hardcoregaming101.net, neoseeker.com, scan.lancastersu.co.uk, wireframe.raspberrypi.com | refused | more press reviews and first-week news |
| github.com folder pages (raw files open) | robots rules | other files of the port; closed bug reports |
| Pages gone (404): videogamer, dailydot, aol, mediacommons, sourceforge, two polygon addresses, a kotaku review, gamerant hack page, helpdeskgeek, stanforddaily, vice, tvtropes YMMV and Trivia | 404 | nothing known to be essential |
| Guessed file names in the port's repository | 404 | none; the files listed above exist |
| IGN, Eurogamer, Fandom, GOG, StrategyWiki, YouTube | known to refuse programs; not tried | their reviews, wiki lists, video of play |

## Not found anywhere
Team size, making time and cost, final number of downloads, download size, inner resolution on PS4, exact age rating, names of the voice actors, official patch notes (none seem to exist), a critics' score on Metacritic.
