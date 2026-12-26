import re
base = "D:/Omar Games/games/024-slime-rancher/"
rows = []
for l in open(base + "_work/tmp/sources.txt", encoding="utf-8"):
    m = re.match(r"\| (https?://\S+) \| (\S+) \| (\S+) \|", l)
    if m:
        rows.append(m.groups())

# (substring of address, group, what came from it); first match wins
R = [
 ("steamcommunity.com/achievements", "X", "listed with the Steam data"),
 ("blog.monomipark.com/archive", "D", "gave no text"),
 ("blog.monomipark.com/page/30", "D", "gave no text"),
 ("blog.monomipark.com/page/28", "D", "gave no text"),
 ("blog.monomipark.com/page/12", "D", "only a short reblog, nothing used"),
 ("blog.monomipark.com/post", "D", "first studio post 2014: world, ranchers, plorts"),
 ("blog.monomipark.com", "D", "studio posts 2014 to 2016: design choices, Moss Blanket, slime splats"),
 ("steamcommunity.com/sharedfiles/filedetails/?id=2468884970", "E", "Steam guide on ranch efficiency: odd onion limit, free range, drone habits"),
 ("steamcommunity.com/sharedfiles/filedetails/?id=1399480849", "E", "Steam guide on all achievements: portal cost, letter timing, club price sums"),
 ("steamcommunity.com/app/433340/guides", "E", "list of Steam guides"),
 # 1 store and official
 ("apps.apple.com", "A", "iOS release, price 7.99 USD, rating 4.8 of 5, controller support, player reviews of the mobile version"),
 ("play.google.com", "A", "Android version: publisher Playdigious, rating, 7+, touch interface, controllers, cloud saves"),
 ("nintendo.com/us/store", "A", "Switch edition: 11 August 2021, size, touch screen, cloud saves, bundled style pack, age rating"),
 ("xbox.com", "A", "Xbox price, release date, ESRB, accessibility features counted (names not shown), add-ons"),
 ("store.playstation.com", "A", "PlayStation price, date, rating 4.54 of 5, add-ons"),
 ("www.gog.com", "A", "frame text only; nothing used"),
 ("humblebundle.com", "A", "price"),
 ("store.steampowered.com/app/671160", "A", "first soundtrack: composer, 37 tracks, track names per zone"),
 ("store.steampowered.com/app/1207000", "A", "second soundtrack and Casey Sessions: 22 tracks"),
 ("store.steampowered.com/app/1079180", "A", "Secret Style Pack: the 20 styles, price"),
 ("store.steampowered.com/app/982310", "A", "Galactic Bundle (free add-on)"),
 ("monomipark.com/press-slime-rancher", "A", "official press kit: sales and player figures, name Slime Rancher Classic"),
 ("monomipark.com/about", "A", "studio facts"),
 ("monomipark.com/games", "A", "list of the studio's games"),
 ("monomipark.com/press", "A", "press page (way to the press kit), awards"),
 ("monomipark.com/", "A", "studio front page"),
 ("playdigious.com", "A", "only the publisher's front page text; nothing used"),
 # 2 wikis
 ("en.wikipedia.org/wiki/Slime_Rancher_2", "B", "part 2: dates, new zones and weather, scores"),
 ("en.wikipedia.org/wiki/Slime_Rancher", "B", "developer, publishers, team, dates, scores, sales of 2017, VR Playground, film"),
 ("en.wikipedia.org/wiki/", "F", ""),
 ("wikiwiki.jp/slimerancher/%E6%93%8D%E4%BD%9C%E6%96%B9%E6%B3%95", "B", "PC controls"),
 ("wikiwiki.jp/slimerancher/The%20Ranch", "B", "plot buildings and upgrades with prices and rules (page changed 2026-05-15)"),
 ("wikiwiki.jp/slimerancher/%E5%90%84%E3%82%B9%E3%83%A9%E3%82%A4%E3%83%A0", "B", "table of all slimes with lowest, start and highest plort price (2020-12-28)"),
 ("wikiwiki.jp/slimerancher/%E7%89%A7%E5%A0%B4", "B", "ranch areas, prices, plots (2026-06-30)"),
 ("wikiwiki.jp/slimerancher/7Zee", "B", "all 28 club ranks, prices and rewards (2025-05-17)"),
 ("wikiwiki.jp/slimerancher/Vacpack", "B", "vacpack upgrades and prices"),
 ("wikiwiki.jp/slimerancher/NPC", "B", "the neighbours and what each asks for"),
 ("wikiwiki.jp/slimerancher/%E3%82%AC%E3%82%B8%E3%82%A7", "B", "all 130 gadgets with plan source and recipe (changed 2022-06-12)"),
 ("wikiwiki.jp/slimerancher/%E3%83%AF%E3%82%A4%E3%83%AB", "B", "page is nearly empty (one line)"),
 ("wikiwiki.jp/slimerancher/%E3%83%84%E3%83%AB", "B", "page is nearly empty (one line)"),
 ("wikiwiki.jp/slimerancher/", "B", "front page: links to the other pages"),
 ("wiki.gg/wiki/Category:", "B", "navigation only (which pages exist)"),
 ("wiki.gg/wiki/Slime_Rancher_Wiki", "B", "navigation only"),
 ("wiki.gg/wiki/Slimes", "B", "navigation and slime list"),
 ("wiki.gg/wiki/Food_", "B", "foods and which slimes eat them"),
 ("wiki.gg/wiki/Slime_Science_Materials", "B", "the 16 materials and their classes"),
 ("wiki.gg/wiki/Slime_Science_", "B", "Lab, refinery, extractors"),
 ("wiki.gg/wiki/Dry_Reef", "B", "layout of the Dry Reef"),
 ("wiki.gg/wiki/Far,_Far_Range", "B", "one-line texts of the zones, other living things"),
 ("wiki.gg/wiki/Stacking", "B", "rule for stacking slimes"),
 ("wiki.gg/wiki/Party_Weekend", "B", "party gordo and ornaments"),
 ("wiki.gg/wiki/Carrot", "B", "carrot: ripening and harvest numbers"),
 ("wiki.gg/wiki/Cuberry", "B", "cuberry facts"),
 ("wiki.gg/wiki/Novice_Gordo_Snare", "B", "recipe and rules of the gordo snare"),
 ("wiki.gg/wiki/Grey_Teleporter", "B", "recipe and rules of a teleporter"),
 ("wiki.gg/wiki/Beatrix", "B", "Beatrix LeBeau: facts and hidden bee signs"),
 ("wiki.gg/wiki/", "B", "slime page: looks, behaviour, lexicon lines"),
 ("pcgamingwiki.com", "B", "engine, system needs, options, field of view, frame cap, stores; three option-menu pictures"),
 ("tvtropes.org/pmwiki/pmwiki.php/Characters", "B", "characters: looks, traits, health comes back by itself, Hobson's choice"),
 ("tvtropes.org/pmwiki/pmwiki.php/YMMV", "B", "knock-out timing, drone limits, sounds, player habits"),
 ("tvtropes.org/pmwiki/pmwiki.php/Funny", "B", "jokes in letters, lexicon and patch notes"),
 ("tvtropes.org/pmwiki/pmwiki.php/Trivia", "B", "cut content (meteor slime, weather, iron mode), Epic give-away"),
 ("tvtropes.org", "B", "day length, clock rules, many small rules and jokes"),
 # 3 press
 ("destructoid.com/reviews/review-slime-rancher", "C", "review 8.5 of 10"),
 ("gameinformer.com", "C", "review 8.5 of 10"),
 ("pcgamer.com", "C", "review 65 of 100"),
 ("pocketgamer.com/slime-rancher/out-now", "C", "mobile release news"),
 ("pocketgamer.com/slime-rancher/review", "C", "review of the mobile version"),
 ("opencritic.com", "C", "average 76, 65 % recommend, 27 reviews; lines from Nintendo Life, Push Square, TrustedReviews, Fextralife and others"),
 ("fextralife.com", "C", "review"),
 ("cgmagonline.com", "C", "review 10 of 10; length; story mails; developer's words on the story"),
 ("nintendojo.com", "C", "review of the Switch edition"),
 ("kinglink-reviews.com", "C", "review 3.5 of 5, tutorial cards"),
 ("clouddosage.com", "C", "review"),
 # 4 interviews and developer
 ("gamedeveloper.com/business/-i-slime-rancher-s-i-lead", "D", "interview 2017: early access, the loop, home"),
 ("gamedeveloper.com/business/-we-have-a-big-hit", "D", "interview: working hours and studio"),
 ("gamedeveloper.com/design/video", "D", "GDC postmortem: the Oblivion bug, limbless slimes"),
 ("gamedeveloper.com/design/-i-slime-rancher-i-dev-give", "D", "interview 2017: cosy play"),
 ("vice.com", "D", "making-of 2019: team, hours, sales, prototype"),
 ("naavik.co", "D", "podcast with Popovich 2025: sales, tutorial, home, sale record"),
 ("siliconera.com/interview", "D", "part 2 interview 2025: accessibility, drones, film"),
 ("siliconera.com/properly", "E", "how largos work"),
 ("inkl.com", "D", "only the first lines (rest behind sign-in)"),
 ("attackofthefanboy.com", "D", "origin of the idea"),
 ("://unity.com", "D", "Unity case study: founders, engine, six million copies, PhysX"),
 # 5 guides
 ("thegamer.com/slime-rancher-all-slimes-ranked", "E", "slime overview"),
 ("thegamer.com/slime-rancher-who-is-casey", "E", "Casey; pictures of six of the letters"),
 ("thegamer.com/slime-rancher-every-slime-location", "E", "where each slime lives, puddle and hunter rules"),
 ("thegamer.com/slime-rancher-tarr", "E", "tarrs and how to beat them"),
 ("thegamer.com/slime-rancher-where-to-get-slime-keys", "E", "gordo places and keys"),
 ("thegamer.com/slime-rancher-how-to-unlock-viktors", "E", "Viktor's Workshop and the Slimeulation"),
 ("thegamer.com/slime-rancher-every-treasure-pod", "E", "all treasure pods per zone and their contents"),
 ("thegamer.com/slime-rancher-best-largo", "E", "good largo pairs"),
 ("thegamer.com/slime-rancher-how-to-find-party", "E", "party gordo"),
 ("thegamer.com/slime-rancher-twinkle", "E", "winter event, chimes, instruments"),
 ("thegamer.com/slime-rancher-guide-containing-quantum", "E", "quantum slimes"),
 ("thegamer.com/slime-rancher-restore", "E", "oases of the Glass Desert"),
 ("thegamer.com/slime-rancher-slime-science", "E", "materials and extractors"),
 ("thegamer.com/slime-rancher-speedrunning", "E", "3-second rule, tutorial switch"),
 ("thegamer.com/slime-rancher-find-lucky", "E", "lucky slimes"),
 ("thegamer.com/slime-rancher-how-to-open", "E", "treasure crackers"),
 ("thegamer.com/slime-rancher-how-to-unlock-moss", "E", "way to the Moss Blanket"),
 ("thegamer.com/beginners-guide", "E", "first steps"),
 ("thegamer.com/slime-rancher-achievement", "E", "achievements"),
 ("thegamer.com/tag", "E", "list of guides"),
 ("pockettactics.com", "E", "lexicon texts of the slimes"),
 ("gameskinny.com/tips/how-to-open", "E", "treasure pods"),
 ("gameskinny.com/tips/where-to-find-all-slime-gordos", "E", "gordo places"),
 ("gameskinny.com/13r67", "E", "ranch guide with early-access prices, largo size"),
 ("gameskinny.com/bhvxc", "E", "gordo snares"),
 ("gameskinny.com/9kter", "E", "way to the Moss Blanket"),
 ("gameskinny.com/2cnof", "E", "new ranchers' slime guide"),
 ("gameplay.tips/guides/1094", "E", "guide to all 57 achievements (11 September 2017)"),
 ("gameplay.tips/guides/2198", "E", "Rush mode guide (20 March 2018)"),
 ("gameplay.tips/guides/965", "E", "7Zee club rewards (21 August 2017)"),
 ("gameplay.tips/guides/874", "E", "where the map posts stand (9 August 2017)"),
 ("bluestacks.com/blog/game-guides/slime-rancher/src-trophy", "E", "achievement names"),
 ("bluestacks.com/blog/game-guides/slime-rancher/src-map", "E", "map overview"),
 ("bluestacks.com/blog/game-guides/slime-rancher/src-beginners", "E", "first steps"),
 ("bluestacks.com/blog/game-guides/slime-rancher/how-to-play", "E", "nothing used beyond the mobile layout"),
 ("almarsguides.com/computer/games/slimerancher/gordolocations", "E", "all gordo places with pictures"),
 ("almarsguides.com/computer/games/slimerancher/walkthrough/slimescience/usefulitems", "E", "what the utility gadgets do; pictures"),
 ("almarsguides.com/computer/games/slimerancher/walkthrough/slimescience", "E", "Slime Science, drill and pump grind; pictures"),
 ("almarsguides.com/computer/games/slimerancher/walkthrough/rangeexchange", "E", "Range Exchange and neighbours' rewards; pictures"),
 ("almarsguides.com/computer/games/slimerancher/walkthrough/beginnersguide", "E", "first steps; pictures"),
 ("almarsguides.com/computer/games/slimerancher/walkthrough/", "E", "walkthrough; money, maps, menus and places read from its pictures"),
 ("almarsguides.com/computer/games/slimerancher/thevaults", "E", "the three vaults; pictures"),
 ("almarsguides.com/computer/games/slimerancher/treasurepods", "E", "treasure pods; pictures"),
 ("almarsguides.com", "E", "list of the guide pages"),
 ("defkey.com", "E", "PC controls"),
 ("harrymack.bandcamp.com/", "A", "composer's page; nothing used"),
 ("gamingonphone.com", "C", "mobile date and price"),
 ("wwwrockpapershotgos", "X", ""),
]
FWHAT = {
 "Bugsnax": "Bugsnax", "Viva_": "Viva Pinata", "Ooblets": "Ooblets", "Astroneer": "Astroneer",
 "Satisfactory": "Satisfactory", "Luigi": "Luigi's Mansion 3", "PowerWash": "PowerWash Simulator",
 "Stardew": "Stardew Valley", "Subnautica": "Subnautica", "Palworld": "Palworld"}

groups = {k: [] for k in "ABCDEF"}
refused = []
for url, date, ans in rows:
    if ans != "OK":
        refused.append((url, ans))
        continue
    for sub, g, what in R:
        if sub in url:
            break
    else:
        g, what = "E", "NOT MAPPED"
    if g == "X":
        continue
    if g == "F":
        what = next((v + ": facts for file 10" for k, v in FWHAT.items() if k in url), "facts for file 10")
    if url == "https://blog.monomipark.com/":
        what = "front page of the blog: hardly any text"
    groups[g].append((url, date, what))

titles = {"A": "Stores, studio and official pages", "B": "Encyclopedias and wikis",
          "C": "Press reviews and news", "D": "Interviews, developer posts and making-of",
          "E": "Guides", "F": "Similar games (Wikipedia)"}

out = []
w = out.append
w("# Slime Rancher: sources\n")
w("All pages were read on 2026-12-25 with the team's shared fetch tool, one request a second, robots.txt obeyed. Addresses of the pictures stand one by one in `images/index.md` (41 addresses). Pictures and texts are for our own study only.\n")
w("## 1. Data collected from Steam\n")
w("| Address | Read on | What came from it |\n|---|---|---|")
w("| https://store.steampowered.com/app/433340/ | 2026-12-25 | store facts (title, developer, genre, languages, price, system needs, add-ons) and reviews per month since 2016 |")
w("| https://store.steampowered.com/news/app/433340/ | 2026-12-25 | all 91 announcements and patch notes: versions, rules changed, sales figures |")
w("| https://steamcommunity.com/achievements/433340 | 2026-12-25 | achievements and the share of players who have them |")
w("| https://steamcommunity.com/app/433340 | 2026-12-25 | players in the game at 00:26 |")
w("| https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ | 2026-12-25 | 157,580 positive and 3,209 negative reviews in all; read in full: a sample of 998 negative and 996 positive ones from ten periods (1,994). Names of reviewers were not kept |")
n = 1
for k in "ABCDEF":
    n += 1
    w("\n## %d. %s\n" % (n, titles[k]))
    w("| Address | Read on | What came from it |\n|---|---|---|")
    for url, date, what in groups[k]:
        w("| %s | %s | %s |" % (url, date, what))

w("\n## %d. Refused, paused or missing pages\n" % (n + 1))
w("`REFUSED` = the site or its robots.txt does not allow programs; we did not try another way in. `PAUSED` = the site asked for a break (too many of us at once). `MISSING` = no such page (error 404 or empty). `web.archive.org` was not used.\n")
w("| Address | Answer |\n|---|---|")
seen_wiki = []
for url, ans in refused:
    if ans == "MISSING" and "slimerancher.wiki.gg/wiki/" in url:
        seen_wiki.append(url.split("/wiki/")[1])
        continue
    w("| %s | %s |" % (url, ans))
w("| slimerancher.wiki.gg, pages that do not exist: %s | MISSING |" % ", ".join(seen_wiki).replace("_", " "))
w("| https://wwwrockpapershotgos.pages.dev/posts/like-a-pc-game-that-nintendo-would-have-made-the-making-of-slime-rancher-and-slime-rancher-2 | a copy of an article that its own site bars to programs: not used |")

w("""
## %d. What is missing because of this

| Missing | Why / where looked |
|---|---|
| The big English fan wiki (Fandom) with its full item pages | refused (error 403); used instead: wiki.gg (mostly about part 2), the Japanese wiki, TV Tropes, guides |
| IGN, StrategyWiki, Neoseeker, SuperCheats, TrueAchievements guides | refused or barred |
| Metacritic critic and user pages | refused; scores taken from Wikipedia and PCGamingWiki |
| Text of the Nintendo Life, Push Square, TrustedReviews and Rock Paper Shotgun reviews | refused; only the lines that OpenCritic shows were used |
| HowLongToBeat | robots.txt; the figure is taken from TheGamer |
| Videos (trailers, GDC talk, letsplays) | not downloaded; sound is described only from written sources |
| Hobson's notes in full and their number; layouts of the Wilds, Nimble Valley and the Slimeulation in full | no open source found |
| Button layouts of PlayStation and Switch (Xbox names found, picture 098); names of the accessibility options on Xbox | no open source found |
| Share of players for the achievements under 34.4 %% | the public Steam page shows only the first 26 |
| Pictures of the plot menu, the Slimepedia page, the knock-out screen | not found among the open pages |
""" % (n + 2))

open(base + "12-sources.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
nm = [u for g in groups.values() for u, d, wh in g if wh == "NOT MAPPED"]
print("written; unmapped:", nm)
print({k: len(v) for k, v in groups.items()}, "refused", len(refused))
