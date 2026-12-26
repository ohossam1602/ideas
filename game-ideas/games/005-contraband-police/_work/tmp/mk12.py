import io,re
rows=[]
for line in io.open("_work/sources-table.txt",encoding="utf-8"):
    m=re.match(r"\| (https?://\S+) \| (\S+) \| (\S+) \|",line)
    if m: rows.append((m.group(1),m.group(2),m.group(3)))
# group, key substring (first match wins), what came from it
D=[
("A","crazyrocksstudios.com/endless-mode","Inspector Mode announcement: ten post elements with three upgrades each, ten ranks, more than 20 entry rules"),
("A","crazyrocksstudios.com/challenge","Challenge Mode announcement"),
("A","crazyrocksstudios.com/remastered","environment update of October 2023"),
("A","crazyrocksstudios.com/?p=118","same endless mode text as above"),
("A","crazyrocksstudios.com/games","official description of the story and setting"),
("A","crazyrocksstudios.com/news","list of official news posts"),
("A","https://crazyrocksstudios.com/","studio history, team of 7, over 600,000 units"),
("A","store.steampowered.com/app/756800/","Contraband Police store page: description, price in US dollars, discount"),
("A","store.steampowered.com/app/3439880","add-on Crimson Fall: content, not released"),
("A","store.steampowered.com/app/1396240","free Prologue and its review share"),
("A","store.steampowered.com/news/app/756800","news front page (little text)"),
("A","store.steampowered.com/feeds/news","newest posts with pictures; add-on news and pictures"),
("A","store.playstation.com/en-us","PS5 page: price, rating, star count, ESRB, offline, release date"),
("A","store.playstation.com/en-gb","UK price and PEGI 18"),
("A","xbox.com/en-US/games/store/contraband-police/9N8L","Xbox page: price, release date, 17 languages, rating, 'in-app purchases' label"),
("B","polygon.com/reviews","press review (3 May 2023); quotes on weighty charm and floaty shooting"),
("B","gamingtrend.com/reviews","press review, score 85 (20 May 2023)"),
("B","gamegrin.com","press review, 7/10"),
("B","gamescreed.com","press review, 3.5/5; weather, voices, music"),
("B","gaming.net","press review, 8/10 (21 July 2026), consoles and PC"),
("B","gamingcypher.com","press review, 9/10"),
("B","moviesgamesandtech.com","press review, 6.5; frequency of attacks"),
("B","ztgd.com","press review of the Xbox version, 7.5"),
("B","fixgamingchannel.com","press review PS5/Xbox, 8; sales of nearly 1.5 million"),
("B","jumpdashroll.com","press review, 8/10"),
("B","thumbculture.co.uk/contraband-police-ps5","press review PS5 (22 Nov 2025) by a police detective; PS5 pictures, weight rule"),
("B","crazygamecommunity.it","Italian press review, 8/10 (9 Nov 2025)"),
("B","sector.sk","Slovak press review, 7.5; fallen colleagues, dark interiors"),
("B","oyungezer.com.tr","Turkish press review, 8/10 (27 Mar 2023)"),
("B","opencritic.com","score 76, 75 % recommend, list of critic reviews (also the Gaming Nexus line)"),
("B","gamingnexus.com","page needs JavaScript: nothing read; its score and line come from OpenCritic"),
("C","gamepretty.com","59 base achievements, staff and cars"),
("C","wemod.com","all 93 achievements with the share of players"),
("C","re-actor.net","gameplay tips on the perfect check"),
("C","steamah.com/?p=106153","copy of the campaign walkthrough with the daily vehicle list"),
("C","steamah.com/?p=105998","copy of the training guide"),
("C","steamah.com/?p=106193","copy of the money tips"),
("C","steamah.com/?p=127952","copy of the anniversary achievement guide"),
("C","steamah.com/contraband-police-campaign","perfect check walkthrough, daily vehicle list"),
("C","steamah.com/contraband-police-police-training","training guide"),
("C","steamah.com/contraband-police-anniversery","anniversary achievements"),
("C","steamah.com/contraband-police-all-road-blocks","six fallen trees and their days"),
("C","steamah.com/contraband-police-tips-for-saving","money tips, ambush, pistol, upkeep"),
("C","steamah.com/contraband-police-basic","basic tips: runners, snake on tyres, prices"),
("C","steamah.com/contraband-police-hidden-treasure","hidden stashes"),
("C","steamah.com/contraband-police-all-vehicle","vehicle types (very short)"),
("C","steamah.com","index pages of the guides (nothing further)"),
("C","kosgames.com","14 secret documents, 8 money crates, road blocks, pleading visitors with names and dates, sniper rank, trade goods"),
("C","commonsensegamer.com/?s=","search list (nothing further)"),
("C","commonsensegamer.com/?p=18052","promotions and pay per check"),
("C","commonsensegamer.com/?p=18314","upgrade tabs and their effects"),
("C","commonsensegamer.com/contraband-police-arrest-or-release","the Gavrilov choice"),
("C","commonsensegamer.com/contraband-police-how-to-save","saving once a day"),
("C","commonsensegamer.com/contraband-police-where-to-find-all-kgp","the 14 secret files by place"),
("C","commonsensegamer.com/contraband-police-how-to-transfer","prisoner transport"),
("C","commonsensegamer.com/contraband-police-how-to-find-hidden","buried money places"),
("C","commonsensegamer.com/contraband-police-how-to-return","returning cargo, Maximov"),
("C","commonsensegamer.com/contraband-police-the-lost-one","mission The Lost One, step by step"),
("C","touchtapplay.com/?p=183681","promotion by experience"),
("C","touchtapplay.com","mission The Lost One (two addresses of one guide)"),
("C","blogs.plitch.com","prison guard, bribes, animal dummies, repair and transport cost"),
("C","gamepressure.com/S013-amp.asp?ID=21024","tips of 9 Mar 2023"),
("C","gamepressure.com/S013-amp.asp?ID=21046","murder case"),
("C","gamepressure.com/S013-amp.asp?ID=21097","Gavrilov choice"),
("C","gamepressure.com/S013-amp.asp?ID=21134","chapters and ending, 10 to 13 hours"),
("C","gamepressure.com/newsroom/contraband-police-a-commercial","sales in the first days, budget"),
("C","gamepressure.com/newsroom/contraband-police-goes-big","sales figures"),
("C","gamepressure.com/newsroom/playway-boasts","sales figures"),
("C","gamepressure.com/newsroom","news and guides: tips, chapters and ending, Gavrilov, cargo, murder"),
("C","gamepressure.com/games/contraband-police/","database page: description, earlier build pictures"),
("C","gamepressure.com/games/contraband-police-crimson","add-on: release estimate, dog, documents"),
("C","vgtimes.ru/guides/96070","full Russian walkthrough with pictures: days, rules, chapter names, endings (dates checked against newspapers)"),
("C","vgtimes.ru/guides/96104","the 8 money stashes"),
("C","vgtimes.ru/guides/96029","the KGP documents"),
("C","vgtimes.ru/games/contraband-police/similar","list of similar games"),
("C","vgtimes.ru/games/contraband-police/screenshots","screenshot list"),
("C","vgtimes.ru/games/contraband-police/","database page: description, date"),
("C","gamerjournalist.com/contraband-police-ending","the two endings"),
("C","gamerjournalist.com/contraband-police-mysterious","murder suspects"),
("C","wotpack.ru/tainstvennoe","murder case, five-minute call, reward 800"),
("C","itemlevel.net/how-long","developer's line: 30 days in the basic mode"),
("C","itemlevel.net/contraband-police-are-bribes","bribes, chance in March 2023"),
("C","itemlevel.net/contraband-police-how-to-remove","tyres: knife or axe"),
("C","itemlevel.net/contraband-police-review","review with civilian and arrest sums"),
("C","itemlevel.net/contraband-police-trade","trade price ranges"),
("C","itemlevel.net/contraband-police-will","endless mode announcement"),
("C","itemlevel.net","guides"),
("C","showgamer.com","warehouse upgrade from the second half of chapter 2"),
("C","techtimes.com","prologue description of the first day"),
("C","pcgamingwiki.com","engine, settings, controller, requirements, no colour-blind mode"),
("C","en.wikipedia.org/wiki/Contraband_Police","developer, publisher, engine, release dates, quotes of the press"),
("C","steamcommunity.com/app/756800/guides","list of Steam guides"),
("C","steamcommunity.com/sharedfiles/filedetails/?id=2949105071","player's guide: tool, weapon, police car numbers, phone services, staff levels, trade ranges, ambush pay"),
("C","gfn.am","playable on GeForce NOW"),
("D","store.steampowered.com/app/239030","Papers, Please: price, reviews, description"),
("D","store.steampowered.com/app/3419520","Quarantine Zone: The Last Check: price, reviews, description"),
("D","store.steampowered.com/app/997010","Police Simulator: price, reviews, description"),
("D","store.steampowered.com/app/733790","Not Tonight: price, reviews, description"),
("D","store.steampowered.com/app/461950","Beat Cop: price, reviews, description"),
("D","store.steampowered.com/app/475550","Beholder: price, reviews, description"),
("D","store.steampowered.com/app/1147550","Not For Broadcast: price, reviews, description"),
("D","store.steampowered.com/app/1149620","Gas Station Simulator: price, reviews, description"),
("D","store.steampowered.com/app/704850","Thief Simulator: reviews, description"),
("D","store.steampowered.com/app/3431040","That's not my Neighbor: price, reviews"),
("D","store.steampowered.com/app/1057180","Border Officer: price, description"),
("D","store.steampowered.com/app/1167820","Airport Contraband: price, description"),
("D","store.steampowered.com/app/4778960","NARROWS: Naval Checkpoint Simulator (not yet out)"),
("D","store.steampowered.com/app/5168460","Cat Customs Simulator (not yet out)"),
("D","store.steampowered.com/app/4413470","Airport Police Contraband Simulator (not yet out)"),
("D","store.steampowered.com/app/3394680","Make the Border Great Again (not yet out)"),
("D","store.steampowered.com/recommended/morelike","Steam's own list of similar games"),
("D","apps.apple.com/us/app/-/id6443985565","phone clone: price, rating, buyer comments"),
("D","apps.apple.com/us/app/papers-please","Papers, Please on phones: price, rating, features"),
("D","nintendo.com","Switch clone of the genre"),
("D","dekudeals.com","price of the Switch clone"),
("D","games.gg","Airport Contraband: features"),
("D","vgtimes.com/game-reviews","review of Quarantine Zone"),
("D","en.wikipedia.org/wiki/","reception and design of the named game"),
("E","store.steampowered.com/search","search page, used only to find addresses"),
]

wrong={"9nrg099dcj65":"another game (Curious Cases), not Contraband Police","app/1623070/":"another game (Master of Magic), not Border Officer"}
groups={"A":"The makers and the shops","B":"Press reviews","C":"Guides, walkthroughs, databases and the encyclopedia","D":"Similar games","E":"Search pages (nothing taken but addresses)"}
got={k:[] for k in groups}; bad=[]; wr=[]; unmatched=[]
for url,date,ans in rows:
    w=[v for k,v in wrong.items() if k in url]
    if w: wr.append((url,date,w[0])); continue
    if ans!="OK": bad.append((url,date,ans)); continue
    for g,key,desc in D:
        if key in url:
            got[g].append((url,date,desc)); break
    else: unmatched.append(url)
out=["# Contraband Police: Sources","",
"All pages were read on 2026-12-25 with the shared fetch tool, which keeps to robots.txt and stops where a site refuses. Saved copies of the text are in `_work/pages/`. Pictures have their own source address in `images/index.md` (34 addresses).",""]
out+=["## Collected for this manual","",
"| File | Address | What came from it |","|---|---|---|",
"| `_work/steam/store.md` | https://store.steampowered.com/app/756800/ | name, developer, publisher, genres, Metacritic 77, recommendations, players in the game |",
"| `_work/steam/news.md` | https://store.steampowered.com/news/app/756800/ | 109 announcements and patch notes: features, dates, changes |",
"| `_work/steam/achievements.md` | https://steamcommunity.com/achievements/756800 | the achievements |",
"| `_work/steam/review-history.tsv` | https://store.steampowered.com/app/756800/ | positive and negative reviews per period |",
"| `_work/reviews/` | https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ (Valve's review interface, fetched by the central collector) | 2,007 reviews fetched, 1,958 with usable text (960 negative, 998 positive), all read; sample from ten periods |",
""]
for g,name in groups.items():
    out+=["## "+name,"","| Address | What came from it |","|---|---|"]
    out+=["| %s | %s |"%(u,d) for u,dt,d in got[g]]
    out+=[""]
out+=["## Pages that refused, paused or were gone","","A refusal was taken as final: no other way in was tried.","","| Address | Answer | What is therefore missing |","|---|---|---|"]
miss=[("trueachievements.com","console achievement details"),("metacritic.com","Metacritic's own critic list (the score 77 comes from Steam's store data)"),
("howlongtobeat.com","average play time"),("wotpack.ru/?s","site search only"),("api.steampowered.com/ISteamNews","nothing: news came from the store page and feed"),
("xbox.com/en-US/search","nothing: the right Xbox page was found another way"),("relicrunners.com","price of the Collector's Edition"),
("id=3207360686","a guide to all vehicles and weapons (Russian)"),("id=3361670042","a guide to trade prices"),("id=3051274759","a guide to all 93 achievements"),
("app/1167820/reviews","player reviews of Airport Contraband"),("polygon.com/23709377","nothing: read at another address"),
("gamingtrend.com/feature","nothing: read at another address"),("thumbculture.co.uk/contraband-police-review/","nothing: read at another address"),
("rapidreviewsuk","one press review"),("Beat_Cop","nothing needed: the store page was read"),("Not_My_Neighbor","nothing needed: the store page was read"),
("Gas_Station_Simulator","nothing needed: the store page was read"),("z4522b","nothing: read at another address"),("9p2v4pjwx8xj","nothing: wrong address"),
("gamingprofessors.cz","one press review (Czech)"),("Not_For_Broadcast/?cc=US","US price of Not For Broadcast on that try (read from another page)"),
("yekbot.com","one database page")]
for u,dt,a in bad:
    m=[v for k,v in miss if k in u]
    out.append("| %s | %s | %s |"%(u,{"REFUSED":"refused","PAUSED":"asked for a pause each time","MISSING":"not found (404 or gone)","FAILED":"failed"}.get(a,a),m[0] if m else "not recorded"))
out+=["","Sites known to refuse programs were not tried: IGN, Eurogamer, Fandom wikis, GOG, StrategyWiki, YouTube.","",
"## Wrong pages (not used)","","| Address | Why not |","|---|---|"]+["| %s | %s |"%(u,w) for u,dt,w in wr]+[""]
io.open("_work/tmp/12-draft.md","w",encoding="utf-8",newline="\n").write("\n".join(out)+"\n")
print("unmatched:",unmatched); print({k:len(v) for k,v in got.items()},len(bad),len(wr))
