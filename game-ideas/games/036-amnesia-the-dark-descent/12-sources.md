# Amnesia: The Dark Descent: Sources

**Date read:** 2026-12-25 for every address in this file. Pages were fetched with the team's shared tool (at most one request a second per site, robots.txt obeyed, no sign-ins, no paid pages). Fan pages, walkthroughs, one reader's essay and reviews are opinions or second-hand accounts and are named as such where they are used. Numbers in brackets are manual files.

## 1. Steam data

| Address | What came from it |
|---|---|
| https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ (app 57300) | 2,036 reviews read (1,037 negative, 999 positive with text; all languages, from ten equal periods between 2010 and today); totals 34,169 positive, 1,966 negative (95%) |
| https://store.steampowered.com/app/57300/ | price, platforms, system needs, store screenshots, reviews per period |
| https://store.steampowered.com/news/app/57300/ | 37 posts: updates, sales, the free giveaway of 15 September 2015, merchandise |
| https://steamcommunity.com/stats/57300/achievements and https://steamcommunity.com/achievements/57300 | three public achievements with rates; 15 hidden |
| https://steamcommunity.com/app/57300/screenshots/ | player screenshots (each picture's address is in `images/index.md`) |

## 2. The developer (Frictional Games)

| Address | What came from it |
|---|---|
| https://www.amnesiagame.com/ | official short text, platforms, features |
| https://frictionalgames.com/?p=587 | press kit: engine, dates, age ratings, team |
| https://frictionalgames.com/games/ | list of games |
| https://frictionalgames.com/category/amnesia-the-dark-descent/ , https://frictionalgames.com/category/amnesia-justine/ , https://frictionalgames.com/category/post-mortem/ , https://frictionalgames.com/category/news/ | lists of posts, used to find them |
| https://frictionalgames.com/2010-10-one-month-after-amnesias-release/ | first-month sales, pre-orders, outlook (00, 03) |
| https://frictionalgames.com/2011-01-four-months-after-amnesias-release/ | sales and discounts (00, 03) |
| https://frictionalgames.com/2011-09-amnesia-one-year-later/ | one-year sales and income (00, 03) |
| https://frictionalgames.com/2011-04-amnesia-the-dark-descent-gets-a-free-expansion/ and https://frictionalgames.com/2011-05-amnesia-justine-now-available-for-everyone-version-1-2/ | Justine, patch 1.2, extra stories |
| https://frictionalgames.com/2011-04-the-portal-2-arg-postmortem/ | how Justine came to be |
| https://frictionalgames.com/2016-10-amnesia-collection-ps4-a-faq/ | PS4 price, frame rate, differences |
| https://frictionalgames.com/2018-09-what-is-amnesias-hard-mode/ | Hard Mode rules |
| https://frictionalgames.com/2019-10-9-years-9-lessons-on-horror/ | the studio's own lessons |
| https://frictionalgames.com/2017-04-mental-models/ , https://frictionalgames.com/2017-05-planning-the-core-reason-why-gameplay-feels-good/ , https://frictionalgames.com/2017-06-gaps-of-the-imagination/ | design ideas looking back |
| https://frictionalgames.com/2020-01-frictional-as-games-of-the-decade/ | survival condition, awards lists |
| https://frictionalgames.com/2020-09-amnesia-is-now-open-source/ | code release |
| https://frictionalgames.com/2025-11-announcing-amnesia-design-works-%f0%9f%8c%b9/ and https://www.lostincult.co.uk/amnesia | the art book |

## 3. Source code and the official modding wiki

Code (GPL-3, own reading): https://github.com/FrictionalGames/AmnesiaTheDarkDescent and the files under https://raw.githubusercontent.com/FrictionalGames/AmnesiaTheDarkDescent/master/ : README.md and, in `amnesia/src/game/`, LuxAchievementHandler (.cpp, .h), LuxArea_Examine, LuxArea_Flashback, LuxArea_Insanity, LuxArea_Ladder, LuxArea_Rope, LuxArea_Script, LuxArea_Sign, LuxCommentaryIcon, LuxCompletionCountHandler, LuxConfigHandler, LuxCredits, LuxDebugHandler, LuxDemoEnd, LuxEffectHandler, LuxEffectRenderer, LuxEnemy, LuxEnemyMover, LuxEnemyPathfinder, LuxEnemy_Grunt, LuxEnemy_ManPig, LuxEnemy_WaterLurker, LuxGlobalDataHandler, LuxHintHandler, LuxInputHandler, LuxInsanityHandler, LuxInteractConnections, LuxInventory, LuxItemType, LuxJournal, LuxLoadScreenHandler, LuxMainMenu, LuxMainMenu_CustomStory, LuxMainMenu_LoadGame, LuxMainMenu_Options, LuxMainMenu_StartGame, LuxMessageHandler, LuxMoveState_Normal, LuxMusicHandler, LuxPlayer, LuxPlayerHands, LuxPlayerHelpers, LuxPlayerState, LuxPlayerState_Interact, LuxPlayerState_UseItem, LuxPostEffects (.cpp, .h), LuxPreMenu, LuxProgressLogHandler, LuxProp_Lamp, LuxProp_OilBarrel, LuxProp_SwingDoor, LuxSaveHandler. What came from them: senses of enemies, sanity, health, light and items, keys, menus, saving, hints, messages (01, 02, 07).

Wiki (the studio's level-maker pages): https://wiki.frictionalgames.com/ and, under https://wiki.frictionalgames.com/page/ : HPL2, HPL2/1.5_Update, HPL2/Engine_Scripts, HPL2/Getting_started, HPL2/Glossary, HPL2/TDD (and Areas, Config_Files, Effects, Entities, Entity_Types, Level_Design, Modding, Scripting, game.cfg, menu.cfg, pre_menu.cfg), HPL2/Tools (and Level_Editor), HPL2/Troubleshooting, HPL2/Tutorials (and Coin_chests, Level_Design, ShowScreenImage(), Skyboxes), the tutorials Hpl2:Tutorials:level_editor: (101, outdoors, tutorial_5, tutorial_6), Hpl2:Tutorials:script: (howtomakenotes, levers_and_secretshelfs, monsterpathnodes, tutorialsformainmenu), Hpl2:Tutorials:scripting: (crowbar, messages, scares by a named modder), and the list page Special:PrefixIndex?prefix=HPL2%2F. What came from them: default values for monsters, areas and sanity; names of endings and items; cut money system (01, 02, 03).

## 4. Walkthroughs and guides

| Address | What came from it |
|---|---|
| https://www.cyberly.org/game-cheats/pc-walkthroughs/amnesia-the-dark-descent.html | whole walkthrough: route, items, puzzles, endings (02, 03) |
| https://gamesradar.com/amnesia-the-dark-descent-puzzle-guide and /2 | second walkthrough (13 September 2010): puzzle steps (02) |
| https://www.pcgamingwiki.com/wiki/Amnesia:_The_Dark_Descent | settings, saves, graphics, input, fixes (00, 04, 07, 09) |
| https://medium.com/@jk-armstrong/psychoanalyzing-amnesia-justine-de02f2dace6d | a reader's essay (15 May 2020): Justine's people, first and last room (02, 05) |
| https://vgtimes.ru/games/amnesia-the-dark-descent/achievements-and-trophies/ | all 18 achievements with descriptions (Russian games site, English texts for 15) (02) |
| https://gamepretty.com/amnesia-the-dark-descent-all-notes-tinderboxes-guide/ | a text list (8 October 2021), said to be compiled from the wiki: all 21 notes and 9 Justine notes by area, all 151 tinderboxes, missable ones (02, 03) |
| https://steamcommunity.com/app/57300/guides/ | list of the player guides, used to find the next two |
| https://steamcommunity.com/sharedfiles/filedetails/?id=829150730 | map guide: says which areas have a map and what is marked on it; players' corrections below it. Only the text is saved, not the map pictures (02, 03) |
| https://steamcommunity.com/sharedfiles/filedetails/?id=824000115 | step-by-step guide to Justine (Russian): four levels, the three rescues, the chases (02) |
| https://mogelpower.de/cheats/loesung.php?id=40142 | the same guide text as GamesRadar, by the same author; used to check unclear lines (02) |
| https://steamcommunity.com/app/57300/discussions/0/810919691058945136 | players on Justine's slide puzzle, 2013-2018 (02) |

## 5. Press reviews and articles

| Address | What came from it |
|---|---|
| https://www.pcgamer.com/review/amnesia-the-dark-descent-review/ | review (00, 08, 09) |
| https://www.destructoid.com/reviews/review-amnesia-the-dark-descent/ | review (05-09) |
| https://www.gameinformer.com/games/amnesia_the_dark_descent/b/pc/archive/2010/09/08/horror-done-right.aspx | review (03-08) |
| https://www.engadget.com/2010/10/29/amnesia-the-dark-descent-review/ | review (07, 09) |
| https://www.shacknews.com/article/65701/amnesia-the-dark-descent-review | review (01, 07-09) |
| https://www.worthplaying.com/article/2011/1/25/reviews/79472-pc-review-amnesia-the-dark-descent/ | review (00, 01, 07, 09) |
| https://www.gamereactor.eu/amnesia-the-dark-descent-review/ | review (06, 08, 09) |
| https://www.bit-tech.net/reviews/gaming/pc/amnesia-the-dark-descent-review/1/ and /2/ | review, "Recommended", 19.99 USD (01, 03, 06, 08) |
| https://adventuregamers.com/article/amnesia_the_dark_descent | review details (03, 05, 08, 09) |
| https://gamecritics.com/brad-gallaway/amnesia-the-dark-descent-review/ | review (00, 06-09) |
| https://www.cubed3.com/features/music-review/amnesia-the-dark-descent | review of the soundtrack (06) |
| https://www.dualshockers.com/amnesia-collection-review/ , https://www.thexboxhub.com/amnesia-collection-review/ , https://www.godisageek.com/reviews/amnesia-collection-review/ | console Collection reviews, read in 2016 and later editions (04-09) |
| https://www.metacritic.com/game/amnesia-the-dark-descent/ and /critic-reviews/?platform=pc ; https://www.metacritic.com/game/amnesia-collection/ ; https://www.metacritic.com/game/amnesia-justine/ | scores and user complaints (00, 09) |
| https://elder-geek.com/2011/01/the-elder-geek-com-2010-game-of-the-year-awards/ , https://www.escapistmagazine.com/news/view/110194-Winners-of-the-Extra-Credits-Innovation-Awards | awards mentioned by the press |
| https://www.gog.com/en/game/amnesia_the_dark_descent | shop page |
| https://www.humblebundle.com/store/amnesia-the-dark-descent | shop price and discount (03) |

## 6. Interviews and developer talk

| Address | What came from it |
|---|---|
| https://www.pcgamer.com/amnesia-the-dark-descent-interview | PC Gamer interview, 2010: aims, fear, length |
| https://www.gamedeveloper.com/design/game-design-deep-dive-i-amnesia-i-s-sanity-meter- | how the sanity meter works |
| https://www.gamedeveloper.com/design/four-ways-to-design-for-horror-from-i-amnesia-i-dev-frictional-games | design lessons |
| https://www.gamedeveloper.com/business/gdc-europe-i-amnesia-i-s-grip-delivers-terrifying-tales-of-immersion | talk about immersion |
| https://www.gamedeveloper.com/game-platforms/road-to-the-igf-thomas-grip-of-frictional-games-talks-i-amnesia-i- | interview at award time |
| https://www.gamedeveloper.com/art/amnesia-the-dark-descent-birth-of-a-monster-part-1- and part-2- (also the address ending part-2) | how the monsters were drawn and animated (04, 05) |
| https://www.denofgeek.com/games/amnesia-horror-history-interview/ | history and rules for monsters |
| https://www.gamesradar.com/creators-amnesia-want-fix-what-resident-evil-and-silent-hill-broke | looking back on horror design (05) |
| https://www.vice.com/en/article/why-the-developers-of-amnesia-waited-10-years-to-make-a-sequel | the long wait for a sequel (08) |
| https://www.escapistmagazine.com/the-terrifying-tale-of-amnesia/ | history of the project, pre-orders |
| https://www.pcgamer.com/amnesia-the-dark-descent-and-a-machine-for-pigs-are-now-open-source/ | code release |
| https://soundctrl.com/blog/chatting-with-mikko-tarmia-video-game-music-composer (June 2012), https://indiegamefans.com/?p=8400 , https://mikkotarmia.com/ , https://mikkotarmia.bandcamp.com/ , https://en.wikipedia.org/wiki/Mikko_Tarmia | the composer and the music (06) |

## 7. Wikipedia

All at https://en.wikipedia.org/wiki/ : Amnesia:_The_Dark_Descent (the Justine address leads to it) , Amnesia:_A_Machine_for_Pigs , Amnesia:_Rebirth , Amnesia:_The_Bunker , Penumbra_(video_game_series) , Soma_(video_game) , Outlast , Alien:_Isolation , Eternal_Darkness , Call_of_Cthulhu:_Dark_Corners_of_the_Earth , Visage_(video_game) , Slender:_The_Eight_Pages , Phasmophobia_(video_game) , Layers_of_Fear , P.T._(video_game) , Resident_Evil_7:_Biohazard , Frictional_Games (the HPL_Engine address leads to it) , Let%27s_Play , PewDiePie. What came from them: facts, dates, sales and scores of the game and of similar games (00, 05, 10).

## 8. Fan pages and mods

| Address | What came from it |
|---|---|
| https://tvtropes.org/pmwiki/pmwiki.php/Videogame/AmnesiaTheDarkDescent and the pages Characters, YMMV, NightmareFuel, Trivia, Funny, Heartwarming, TearJerker, Headscratchers, WMG (same address with that word before /AmnesiaTheDarkDescent) | fan-made lists: monsters, story, fan theories, jokes (01, 02, 04, 05) |
| https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/Amnesia | the series |
| https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/AmnesiaCustomStories | player-made stories (02) |
| https://www.moddb.com/games/amnesia-the-dark-descent and /mods and /images | number of mods (1,092), images (00, 02) |
| https://www.moddb.com/mods/penumbra-necrologue , https://www.moddb.com/mods/white-night | two well-known custom stories (02) |
| https://www.worthplaying.com/article/2009/5/18/news/61747-unknown-new-screens , https://www.worthplaying.com/article/2009/11/3/news/69903-unknown-now-known-as-amnesia-the-dark-descent-screens/ , https://www.worthplaying.com/article/2010/6/23/news/75147-amnesia-the-dark-descent-gets-delayed-new-release-date-screens/ , https://www.worthplaying.com/article/2010/8/30/news/76527/ | news about the delay and early screenshots (00, 04) |

Some guessed addresses answered with unrelated pages or nothing useful; nothing was taken from them: shacknews article 66059, macworld 210868, nintendoworldreport 51656, cubed3 review 4359, esrb rating 29731, opencritic game 3541, nintendo.com (en-gb 1637467 and the US shop page), the gamepressure index pages, gamingnexus, avault, computergames.ro, gamerfuzion (a video-link page), and three gamedeveloper addresses under /design/ (postmortem, lying-to-players, sanity-mechanic).

## 9. Pages that refused (final, not tried another way)

| Site | What we wanted |
|---|---|
| amnesia.fandom.com, strategywiki.org | notes, diaries, item and area lists, Justine |
| trueachievements.com, psnprofiles.com, exophase.com, steamhunters.com, astats.astats.nl, completionist.me, xboxachievements.com, truetrophies.com, playstationtrophies.org, trophieshunter.com, stratege.ru | hidden achievements and trophies |
| howlongtobeat.com | play times |
| gamespot.com, eurogamer.net, rockpapershotgun.com, telegraph.co.uk, pushsquare.com, nintendolife.com, 4players.de, jeuxvideo.com, jayisgames.com, diehardgamefan.com, gamernode.com, gamersglobal.de, hardcoregaming101.net | more reviews |
| gamesindustry.biz | the sales article (Wikipedia used instead) |
| mobygames.com, giantbomb.com, igdb.com, pegi.info, store.epicgames.com, vgmdb.net, neoseeker.com, en.riotpixels.com | credits, ratings, soundtrack list, screenshots |
| lparchive.org | a picture diary of a play-through |
| github.com (tree and search pages; the raw files are open), moddb.com mod lists sorted by rating or visits | convenience pages |
| api.steampowered.com achievement percentages (robots.txt does not allow it) | rates of hidden achievements |
| reindeer-pomegranate-pk38.squarespace.com | composer interview |

## 10. Pages that were not there (404 or similar)

kotaku.com.au (legacy article), polygon.com (2012 sales), blog.playstation.com, xbox.com and microsoft.com shop pages, commonsensemedia.org, tuni.fi, hardcoregamer.com, gamespew.com, thesixthaxis.com, playstationlifestyle.net, vooks.net, switchaboo.com, relyonhorror.com, hookedgamers.com, gamingunion.net, gry-online.pl, adventurecorner.de, gameboomers.com, visualwalkthroughs.com, walkthroughking.com, gamenguides.com (Justine guide), some Frictional posts and wiki pages, three ModDB mods, the Bandcamp album page, two Wikipedia pages (series, soundtrack), two TV Tropes Characters pages and ShoutOut, the game.cfg file (it is not in the code release), a few achievement handler files that do not exist in the code.

The first repair (2 January 2027) used only pages already saved here: no web page could be opened on that computer, and no address was tried.

## 11. What is therefore missing

| Missing | Why |
|---|---|
| Unlock rates of the 15 hidden achievements | Steam hides them; its open percentage address is closed to programs by robots.txt |
| Full texts of notes, diaries and loading texts; number of diary pages | Fandom and StrategyWiki refuse; two walkthroughs and a note list do not give them |
| Floor plans as pictures | they exist in two Steam guides (829150730 for both stories, 824000115 for Justine), but only their text is saved and the pages could not be opened again on 2 January 2027. The layouts in `02` are written from the walkthroughs |
| Pictures of the main menu, the journal with its lists, a death screen, the Brute, the water monster in action, insects on the screen | not among the 186 pictures found (looked through twice) |
| How long a full lantern burns | the speed is a setting without a published value; no guide gives a time, reviews only impressions (N418 a minute, N428 one or two minutes) |
| Real damage per blow of each monster, and the sanity limits | the code reads them from files that were not released |
| What the wooden crank from the Control Room is for | both walkthroughs pick it up, neither says where it is used |
| Exact player-unit values in the shipped settings files | the settings files are not part of the code release; editor defaults are used and marked "(editor)" |
| Figures for sales after 2012 and player counts per platform | only old figures found |
| Full text of the official press-kit pictures | only offered through Google Drive, which was not allowed |
