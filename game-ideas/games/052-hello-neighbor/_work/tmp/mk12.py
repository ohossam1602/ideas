import subprocess,re
rows=[]
out=subprocess.run(['bash','-c','"D:/Omar Games/tools/gm" sources 052'],capture_output=True,text=True,encoding='utf-8').stdout
for l in out.split('\n'):
    m=re.match(r'\| (http\S+) \| (\S+) \| (\w+) \|',l)
    if m: rows.append((m.group(1),m.group(2),m.group(3)))
W='https://helloneighbor.wiki.gg/wiki/'
wiki={
'Full_Release':'release overview, many screenshots','Skrondolny%27s_Guide_to_Hello_Neighbor':'player walkthrough (includes a glitch route for Act 3)','Hello_Neighbor_Wiki':'overview','Hello_Neighbor':'engine, ports, team, patch summary','Locations':'place list','Press-Kits':'press material','Act_1_(Hello_Neighbor)':'Act 1 story, objects','Act_2_(Hello_Neighbor)':'Act 2 story, puzzles','Act_3':'Act 3 puzzles, items, shove','Act_Finale':'finale steps','Art_style':'two art styles and why','Achievements':'17 achievements with both names','Theodore_Peterson':'looks, biography, AI, speed','Fear_Darkness':'room','Fear_Supermarket':'room, crouching sign','Fear_School':'room','Nightmares':'four dream scenes','Fear_Hospital':'cut room','910_Friendly_Court':'his house','909_Friendly_Court':"player's house, poster",'Basement':'basement layout','Nicky_Roth':'looks, powers, story','Aaron_Peterson':'looks, story','The_Thing':'figure and role','Mya_Peterson':'looks, story','Diane_Peterson':'looks, story','Final_Boss':'finale boss','Giant_Neighbor':'finale boss, pictures','Command_Console':'console','Glitches_and_Bugs':'known bugs','Hello_Neighbor/Patch_Notes':'patches 1.1 to 1.3 and the 2026 console update','Hello_Neighbor/Concept_Art':'concept drawings (pictures)','Scrapped_Storylines':'dropped stories','Objects':'object list','Keys':'keys','Security_Camera':'cameras','Bear_Trap':'traps','Elevator':'lift shaft','Lift':'outdoor lift (picture)','Train':'train','Birthday_Room':'puzzle','Flooded_Room':'puzzle, pictures','Pitching_Machine_Room':'puzzle','Night_and_Day_Rooms':'moon and sun doors','Storage_Room':'picture','House_M13':'easter egg','Windmill':'windmill','Subway_of_the_Subconscious':'train and stations','The_Full_Game%27s_Fear_Levels':'fear rooms','Phonographs':'green and red gramophones','Globe':'freezing globe','Golden_Apple':'hidden tree','Toy_Rifle':'rifle','Umbrella':'umbrella','Electromagnet':'magnet','Giant_Magnet':'big magnet','Sharkotron':'shark','Wardrobe':'hiding','Vacuum_Cleaner':'vacuum','Jar_of_Glue':'glue','Tomato':'tomatoes','Television':'television','Fuse_Box':'power','Generator':'generator','Mannequin':'mannequins','Mannequin_Teacher':'school teacher','Missing_Poster':'posters','Door':'doors','Window':'windows','Box':'boxes','Raven_Brooks':'town','City':"Nicky's city",'Nicky_Roth%27s_Apartment':'flat','Nicky_Roth%27s_Car':'car','Mr._Peterson%27s_Car':'car (picture)','Error_World':'secret world','Unreal_Engine_Missing_Script':'secret','Hello_Mod_Kit':'mod kit','Secrets_and_Easter_Eggs':'secrets','Soundtrack':'composer and tracks','Alpha_1':'test build','Alpha_2':'test build','Alpha_3':'test build','Alpha_4':'test build','Pre-Alpha':'test build','Beta_3':'test build'}
other=[
('en.wikipedia.org','facts, sales, series, reception'),
('gamedeveloper.com/design','interview with the lead designer (AI, puzzles, art, story)'),
('gamedeveloper.com/business','chief executive on sales and reviews'),
('gamingbolt.com/hello-neighbor-2','interview on the first game\'s AI'),
('gamingbolt.com/hello-neighbor-interview','producer interview'),
('gamingdebugged.com','early developer interview'),
('news.xbox.com/en-us/2017','designer on aims'),
('news.xbox.com/en-us/?p','the same Xbox Wire post by its short address'),
('news.xbox.com/en-us/','Xbox news front page (not used)'),
('impulsegamer.com','producer interview (sound, traps)'),
('gamesradar.com','preview of 2016'),
('engadget.com/2016/09/30','preview, marketing line about the AI'),
('gamepressure.com/editorials','hands-on of 2016'),
('gamepressure.com/hello-neighbor/controls','control icons (too small to read)'),
('gamepressure.com','guide index'),
('gamegrin.com','preview (audio, tension)'),
('pcgamer.com/hello-neighbor-review','review 38/100'),
('pcgamer.com/uk','announcement, length aim'),
('gameinformer.com','review 3.75/10 (controls, sound)'),
('gameskinny.com/05dka','Act 1 walkthrough'),
('gameskinny.com/trrz1','Act 2 walkthrough'),
('gameskinny.com/tips/hello-neighbor-act-3','Act 3 walkthrough'),
('gameskinny.com/tips/hello-neighbor-complete-achievements','achievement guide'),
('gameskinny.com/tips/hello-neighbor-friendly','Friendly Mode'),
('gameskinny.com/tips/hello-neighbor-1003063','decoded story clues'),
('gameskinny.com/reviews/hello-neighbor-review','review 7/10'),
('gameskinny.com/reviews/hello-neighbor-alpha','review of an alpha'),
('gameskinny.com/games','game card'),
('primagames.com','walkthrough (little used)'),
('wccftech.com','review 4/10'),
('bit-tech.net','review, screenshots'),
('avclub.com','review'),
('cogconnected.com','review'),
('thexboxhub.com','review'),
('purenintendo.com','review 7.5/10 (Switch)'),
('pluggedin.com','content review'),
('commonsensemedia.org','age advice'),
('esrb.org','ESRB rating and content summary'),
('nintendo.com/en-gb','PEGI 7, release, size'),
('nintendo.com/us','Switch page'),
('store.playstation.com','PlayStation page (did not clearly match this title)'),
('steamcommunity.com/stats','achievement list: 17, 9 marked rare; no percentages in the page'),
('apps.apple.com','phone rating, age, in-app purchases and prices, device needs, a few reviews'),
('play.google.com','phone rating, downloads, ads, purchases, player reports'),
('metacritic.com','critic scores (PC)'),
('opencritic.com','critic average and the review list'),
('pcgamingwiki.com','engine, settings, saves, limits'),
('steamspy.com','owners, playtime, followers'),
('steamcharts.com','player counts'),
('tvtropes.org','tropes: speed, tone, foreshadowing'),
('helloneighborgame.com/hn-mediakit','official pictures'),
('tinybuild.com/helloneighbor','official page, pictures'),
('tinybuild.com/single-post/Hello-Neighbor-Beta3','producer\'s Beta 3 update'),
('tinybuild.com/single-post/8-years','2026 sales post'),
('tinybuild.com/single-post/hello-neighbor-animated','animated series'),
('interfaceingame.com','menu, HUD and keyhole pictures'),
('store.steampowered.com/app/767890/?cc=us','add-on with songs: US prices'),
('store.steampowered.com/app/767890','add-on with songs (prices of another region, not used)'),
('store.steampowered.com/app/1321680','sequel, series'),
('store.steampowered.com/app/859570','series game'),
('store.steampowered.com/app/960420','series game'),
('store.steampowered.com/app/962580','store page, not used'),
('store.steampowered.com/app/1795220','store front page, not used'),
('store.steampowered.com/app/','similar game (date, reviews, description) for file 10'),
('store.steampowered.com/search','search for similar games'),
('steamcommunity.com/sharedfiles','guide or screenshot pages (pictures)'),
]
def what(u):
    if u.startswith(W):
        k=u[len(W):]
        if k.startswith('Category:'): return 'page list'
        return 'wiki: '+wiki.get(k,'page')
    low=u.lower()
    for k,v in other:
        if k.lower() in low: return v
    return 'page'
ok=[r for r in rows if r[2]=='OK']; bad=[r for r in rows if r[2]!='OK']
def tab(rs):
    return ['| Address | Read on | What came from it |','|---|---|---|']+[f'| {u} | {d} | {what(u)} |' for u,d,a in rs]
L=['# Hello Neighbor: sources','',
'All pages were fetched with the shared tool, one request a second, respecting robots files. A site that refused was not asked again. Pictures and their addresses are listed one by one in `images/index.md` (46 addresses). Reviews, patch notes and achievement text came from Valve\'s own interfaces.','',
'## Steam data','',
'| Source | Address | Read on | What came from it |','|---|---|---|---|',
'| Store facts | https://store.steampowered.com/app/521890/ | 2026-12-25 | price, dates, languages, description, review history, achievement count |',
'| Reviews | https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ | 2026-12-25 | 999 negative and 1,090 positive reviews (most helpful of ten periods, all languages), totals 30,479 positive and 4,769 negative; read by an earlier teammate, tallied in files 08 and 09 |',
'| Announcements | https://store.steampowered.com/news/app/521890/ | 2026-12-25 | 85 posts: patch notes, dates |',
'| Players in game | https://steamcommunity.com/app/521890 | 2026-12-25 | 570 playing at 00:28 (PC time) |',
'| Achievements | https://steamcommunity.com/achievements/521890 | 2026-12-25 | 17 hidden achievements (names not shown) |','',
'## Official, press, guides, data','']
L+=tab([r for r in ok if not r[0].startswith(W)])
L+=['','## Wiki pages (helloneighbor.wiki.gg)','',
'Read by teammates for facts about rooms, items, characters and test builds. The wiki is written by fans; several pages are marked unfinished or carry cut content.','']
L+=tab([r for r in ok if r[0].startswith(W)])
L+=['','## Refused, paused or missing','',
'| Address | Answer |','|---|---|']+[f'| {u} | {a} |' for u,d,a in bad]
L+=['',
'## What is missing and where it was looked for','',
'| Missing | Where it was looked for |','|---|---|',
'| Play times from HowLongToBeat | the site refuses programs |',
'| Reviews of GameSpot, Nintendo Life, Push Square, Trusted Reviews, Ars Technica, HyperX | refused; their scores or verdicts are known from Wikipedia and OpenCritic pages |',
'| Credits list (MobyGames), Kickstarter and business articles (Rock Paper Shotgun, GamesIndustry.biz), speedrun.com | refused |',
'| IGN and Eurogamer review pages | not requested: both are known to refuse programs; their scores come from the OpenCritic listing |',
'| Xbox One Metacritic score 42 (13 reviews) | taken from a search excerpt, page not opened |',
'| Achievement percentages | the Steam stats page shows none to an unsigned visitor (read after a pause) |',
'| Console prices, Xbox and PlayStation pad layout | Nintendo, PlayStation and gamepressure pages: nothing usable |',
'| Sales per platform | not published in the pages read |',
'| Full dialogue or text | the game has none to quote |']
open('D:/Omar Games/games/052-hello-neighbor/12-sources.md','w',encoding='utf-8',newline='\n').write('\n'.join(L)+'\n')
print(len(ok),len(bad))
