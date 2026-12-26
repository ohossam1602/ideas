import re, sys, urllib.parse, collections
sys.stdout.reconfigure(encoding="utf-8")
B = r"D:/Omar Games/games/055-neighbours-from-hell/"
rows = []
for line in open(B + "_work/tmp/sources.txt", encoding="utf-8"):
    p = [x.strip() for x in line.split("|")]
    if len(p) >= 4 and p[1].startswith("http"):
        rows.append((p[1], p[2], p[3]))

def W(u):
    return u.replace("|", "%7C")

groups = [
 ("Reference works and databases", [
  (r"en\.wikipedia\.org/wiki/Neighbours_from_Hell$", "Release dates, credits, publishers, review scores, console and DS versions"),
  (r"en\.wikipedia\.org/wiki/Neighbours_from_Hell_2", "Part 2 dates and scores"),
  (r"ru\.wikipedia\.org/wiki/Как_достать_соседа$", "Development, reception, critics' remarks (IGN, others), engine name"),
  (r"ru\.wikipedia\.org/wiki/Как_достать_соседа_2", "Part 2 facts"),
  (r"pcgamingwiki", "Technical facts: resolution, settings files, controls, patches, engine, save files"),
  (r"tvtropes", "Story, characters, sounds, naming; community-written"),
  (r"nextquest\.dev|rawg\.io", "Opened for player ratings and play time; not used"),
  (r"gamesdb\.launchbox", "DS version data"),
  (r"gamepressure", "Dates, platforms, user rating, similar games"),
 ]),
 ("Guides", [
  (r"gry-online\.pl/poradniki", "Level-by-level walkthrough of part 1: items, pranks, minimum ratings, time limits (Polish)"),
  (r"gry-online\.pl/newsroom", "Announcement news of 2003 (early design with a popularity gauge)"),
  (r"pc-walkthroughs/neighbors-from-hell-2", "Part 2 walkthroughs: items, coins, pranks per episode, the steady-hand task"),
  (r"cyberly\.org/game-cheats/pc/", "Part 1 cheat page: season trophy thresholds, the pets that postpone the neighbour"),
  (r"pc-walkthroughs/neighbors-from-hell\.html", "Answered with the site's home page; nothing used"),
  (r"stopgame\.ru/show/2732", "Walkthrough of part 1 with English level names"),
  (r"stopgame\.ru/show/2767", "Walkthrough of part 2, best times, hardest award"),
  (r"stopgame\.ru/show/134590", "Speedrun page; only comments, nothing used"),
  (r"filedetails/\?id=2256998944", "A player's Chinese guide of 16 October 2020: the remaster's seasons with their episodes, items and pranks"),
 ]),
 ("Store pages, patch notes, achievements, publisher", [
  (r"store\.steampowered\.com/app/1283190|api/appdetails\?appids=1283190", "Remaster store facts: date, price, languages, review score, age notes"),
  (r"store\.steampowered\.com/feeds/news", "Patch history of the remaster (1.0.3 to 1.0.5), announcements"),
  (r"steamcommunity\.com/stats/1283190", "The 11 achievements with their percentages"),
  (r"apps\.apple\.com/(us/)?app/neighbours", "Phone versions: price, rating, age rating, reviews"),
  (r"nintendo\.com/store", "Switch page: developer name MIG, ratings, size"),
  (r"xbox\.com", "Xbox page: developer and publisher names, PEGI rating"),
  (r"handy-games\.com|thqnordicmobile\.com|media\.thqnordicmobile", "Publisher pages and press kit: description, screenshots, key art, mobile release news"),
 ]),
 ("Press reviews and press news", [
  (r"worthplaying\.com/article/2003/8/28", "Full PC review of part 1 (8.4)"),
  (r"gamespew", "Remaster review (6/10)"),
  (r"thexboxhub", "Remaster review"),
  (r"3rd-strike", "Remaster review (7.5) and intro film picture"),
  (r"opencritic", "Remaster critic average and short quotes (Softpedia among them)"),
  (r"heypoorplayer", "Remaster review (3.5/5)"),
  (r"metacritic\.com/game/neighbors-from-hell|metacritic\.com/game/neighbours-back", "Scores and one-line critic quotes for part 1, GameCube and remaster"),
  (r"xboxtavern", "Remaster review (6.3)"),
  (r"generacionxbox", "Remaster review (70) and the original console modes"),
  (r"culturedvultures", "Remaster review (4/10)"),
  (r"criticalhit", "Remaster review (7.5)"),
  (r"sector\.sk", "Remaster review (8.0), desert island hint"),
  (r"noobfeed", "Remaster review (45)"),
  (r"gamershell", "Old review of part 1"),
  (r"gamezone\.com/gzreviews", "Old review of part 1"),
  (r"videogamer", "Old review page"),
  (r"impulsegamer", "Review of part 2 (6.5/10)"),
  (r"gamesxtreme", "Review of part 2"),
  (r"honestgamers", "GameCube score"),
  (r"vgchartz", "Reader review and data"),
  (r"nintendoworldreport", "GameCube page and pictures"),
  (r"psillustrated", "US release of part 2 and price (2006)"),
  (r"press\.handy-games", "Mobile release announcement"),
  (r"worthplaying\.com/article/2005/1/17", "JoWooD press text: more than 200,000 sold, console version"),
  (r"worthplaying\.com", "Announcements, release dates, demo news, screenshots (part 1, part 2, console, DS)"),
 ]),
 ("Player communities and fan work", [
  (r"dtf\.ru/959549", "Retrospective on part 1 and 2 (rage rules, console differences)"),
  (r"dtf\.ru/trophyhunter", "GameCube version: modes, difficulty levels"),
  (r"vgtimes", "User article on the series and the remaster"),
  (r"stopgame\.ru/game", "Reader score and reader reviews"),
  (r"playground\.ru/neighbours_from_hell/(guide|cheat|file|news)", "Fan mods, level editor, fan remaster, 20th anniversary news"),
  (r"playground\.ru|pix\.playground", "Ratings, release dates, screenshot gallery (pictures)"),
  (r"itch\.io", "A game-jam homage (Evil is Entertained)"),
  (r"gry-online|steamcommunity\.com/app", "Steam guide lists (not read, see below)"),
 ]),
 ("Similar games (for file 10)", [
  (r"metacritic\.com/game/ghost-master/critic-reviews", "Another game of the same name; nothing used"),
  (r"apps\.apple\.com/us/app/scary-teacher", "Scary Teacher 3D: description, price, rating"),
  (r"wikipedia\.org/wiki/(Spy_vs|Ghost_Master|Little_Computer|Untitled_Goose|Party_Hard|Hello_Neighbor|The_Incredible|Beholder|Hitman|Do_Not_Feed|Thief_Simulator)", "What each game is, reception"),
  (r"store\.steampowered\.com/appreviews/", "Answered with Steam's front page; nothing used"),
  (r"store\.steampowered\.com/api/appdetails\?appids=(521890|837470|356570|475550|704850|241240|658850|1659040|6200|3289090)", "Price, release date, developer"),
  (r"store\.steampowered\.com/app/(521890|837470|356570|475550|704850|241240|658850|1659040|6200|3289090)", "Store description, price, review rating and totals"),
  (r"store\.steampowered\.com/api/storesearch", "Search used to find the store pages"),
  (r"metacritic\.com/game/(ghost-master|thief-simulator|do-not-feed|party-hard)", "Critics' one-line verdicts"),
 ]),
]

skip = [r"store\.playstation\.com"]
used = set()
out = []
out.append("# Neighbours from Hell: sources")
out.append("")
out.append("All pages were read on 2026-12-25 through the shared fetch tool, one request a second per site, with robots.txt obeyed. Addresses that answered are listed with what came from them; pages that refused or were missing are listed at the end with what is therefore missing.")
out.append("")
out.append("## Steam data gathered before the research")
out.append("")
out.append("| Source | What came from it |")
out.append("|---|---|")
out.append("| https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ (app 260750) | The sample of 75 negative and 1,099 positive reviews of the originals (1,161 usable), totals 3,126 / 75 |")
out.append("| Steam store data of app 260750 and its news and achievement feeds | Store facts, review history by month, the one announcement |")
out.append("")
okrows = [r for r in rows if r[2] == "OK" and not any(re.search(s, r[0]) for s in skip)]
for title, rules in groups:
    lines = []
    for url, date, status in okrows:
        if url in used:
            continue
        for rx, what in rules:
            if re.search(rx, urllib.parse.unquote(url)) or re.search(rx, url):
                lines.append("| %s | %s |" % (W(url), what))
                used.add(url)
                break
    if lines:
        out.append("## " + title)
        out.append("")
        out.append("| Address | What came from it |")
        out.append("|---|---|")
        out.extend(lines)
        out.append("")
rest = [r[0] for r in okrows if r[0] not in used]
if rest:
    print("UNGROUPED:", rest)
# Steam review calls (Valve's documented interface)
api = [r for r in okrows if "IUserReviewsService" in r[0]]
if api:
    out.append("## Steam review interface")
    out.append("")
    out.append("| Address | What came from it |")
    out.append("|---|---|")
    for url, date, status in api:
        u = urllib.parse.unquote(url)
        if '"num_per_page":1,' in u:
            what = "Review totals (originals)" if '"appid":260750' in u else "Review totals (remaster)"
        elif '"review_type":2' in u:
            what = "Remaster negative reviews, one page of up to 100 (all 266 were fetched over three pages)"
        elif '"review_type":1' in u:
            what = "Remaster positive reviews, the newest 100"
        else:
            what = "Remaster most helpful English reviews, 100 (86 positive, 14 negative)"
        out.append("| %s | %s |" % (W(url), what))
    out.append("")

out.append("## Known only from a search result (page not opened)")
out.append("")
out.append("| Fact | Where it stands |")
out.append("|---|---|")
out.append("| GameCube standard mode: season 1 has 26 pranks and needs 20, season 2 has 34, season 3 has 40 | 02, section 8; search summary of retroachievements.org, which refuses programs |")
out.append("| Console level names Peeping, Do It Yourself, Barbecue, Finale, PicnicBoat | 02, section 8; search summary of speedrun.com, which refuses programs |")
out.append("| Credits: Noah Falstein (design consulting), Erik Simon (head of development) | 00; search summary of mobygames.com, which refuses programs |")
out.append("")

miss = [(u, s) for u, d, s in rows if s != "OK" and not any(re.search(x, u) for x in skip)]
why = [
 (r"retroachievements", "Console level names and prank counts"),
 (r"trueachievements", "Remaster achievement details"),
 (r"mobygames", "Team size, company history"),
 (r"giantbomb", "Another database entry"),
 (r"softpedia", "Full remaster review (one line via OpenCritic)"),
 (r"epicgames", "Epic store data"),
 (r"cyberly\.org/game-cheats/pc-walkthroughs/$", "Directory listing only"),
 (r"api\.steampowered", "Steam's achievement and news interfaces (robots.txt); the community achievements page and the store news feed were used instead"),
 (r"pix\.playground\.ru.*p=", "Further gallery pages with pictures"),
 (r"playground\.ru/neighbours_from_hell/(screenshots|gallery|screenshot|photos)", "Wrong address; the real gallery page was used"),
 (r"bonusstage|gamespot", "More press or player reviews"),
 (r"howlongtobeat", "Measured play times"),
 (r"speedrun", "Fastest runs"),
 (r"cincinnati", "Full review (excerpt via Metacritic)"),
 (r"toucharcade", "A phone-version review"),
 (r"intelligent-artifice", "The producer's blog (only a search summary seen)"),
 (r"jeuxvideo", "A French review (only its scores, via Wikipedia)"),
 (r"gamekult|gamespy|thunderboltgames|realgamer|gamezone\.com/news", "Old reviews and news"),
 (r"play\.google", "Android store page: Android price and rating not found"),
 (r"nintendo\.com/en-gb", "European Switch page"),
 (r"de\.wikipedia", "German article (none found)"),
 (r"handy-games|thqnordicmobile\.com/games", "Publisher pages for the old compilation and phone season 1"),
 (r"steamcommunity\.com/app", "Steam guide lists (paused by the site; not read). One guide linked in a player review was read later"),
 (r"pcgamingwiki", "Wrong spelling of the address; the right page was read"),
 (r"cavac\.at", "A personal wiki page about the game; its robots.txt could not be read"),
]
out.append("## Refused, missing or paused")
out.append("")
out.append("Never tried again and never worked around.")
out.append("")
out.append("| Address | Answer | What is therefore missing |")
out.append("|---|---|---|")
for url, status in miss:
    w = "Nothing important"
    for rx, what in why:
        if re.search(rx, url):
            w = what
            break
    out.append("| %s | %s | %s |" % (W(url), status.lower(), w))
out.append("")
out.append("## Other notes")
out.append("")
out.append("- IGN, Eurogamer, Fandom wikis, GOG, StrategyWiki and YouTube are known to refuse programs and were not fetched. Eurogamer and IGN lines in this manual come from Wikipedia or Metacritic.")
out.append("- The DTF picture host (leonardo.osnova.io) refused under robots.txt; its pictures are missing.")
out.append("- Not found anywhere: a developer interview or making-of, a review text of the 2005 console version, a review of the DS version, the exact rating formula.")
out.append("- Picture sources: every picture's source address is in `images/index.md`; the pictures came from PlayGround.ru (and its gallery host), Steam community and store screenshots, the publisher's press kit, WorthPlaying, Apple's store, 3rd-strike, TheXboxHub, Hey Poor Player and Nintendo World Report.")
out.append("")
open(B + "12-sources.md", "w", encoding="utf-8", newline="").write("\n".join(out))
print("ok rows:", len(okrows), "used:", len(used), "missing:", len(miss))
