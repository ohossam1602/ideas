import os, re, sys
from collections import OrderedDict, Counter
sys.stdout.reconfigure(encoding="utf-8")
D = r"D:\Omar Games\games\039-little-nightmares"
rows = []
for l in open(os.path.join(D, "_work", "tmp", "sources3.txt"), encoding="utf-8"):
    if l.startswith("| http"):
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        rows.append(c[:3])

# (part of address, group, what came from it); first match wins
N = []
def n(key, group, text):
    N.append((key, group, text))

OFF = "A. The makers, the publisher, official shops and age boards"
STEAM = "B. Steam shop pages and shop data"
WIKI = "C. Wikipedia and PCGamingWiki"
GUIDE = "D. Guides and player databases"
PRESS = "E. Reviews in magazines"
TALK = "F. Interviews, making-of and news"
NONE = "G. Refused, missing or paused, and what is therefore missing"

# refused / missing / paused / failed
n("blog.playstation.com", NONE, "Makers' article on how the look took shape. Missing: their own words on the art beyond other interviews.")
n("trueachievements.com", NONE, "Achievement walkthrough. Covered by PowerPyx, GamesRadar, Gameranx.")
n("blog.hyperx.com", NONE, "Walkthrough hub. Covered by other guides.")
n("gamespot.com", NONE, "Review text. Only its score (8) is used, through Wikipedia and OpenCritic.")
n("twinfinite.net", NONE, "Review text.")
n("polygon.com/2017/4/21/15363706", NONE, "Wrong address. The review was read later at its right address (group E).")
n("gamerevolution.com", NONE, "Review text.")
n("thenerdstash.com", NONE, "Review, page gone.")
n("play.google.com", NONE, "Wrong address. The Google Play page was reached through playdigious.com (group A).")
n("toucharcade.com", NONE, "Forum talk of phone players.")
n("nintendolife.com", NONE, "A view of the Switch version (screen, loading).")
n("techraptor.net", NONE, "Guessed address. The review is known only by its score on OpenCritic.")
n("thesoundarchitect.co.uk", NONE, "Interview with the sound team. Only search-result text is used (helpers of the composer, music and alertness).")
n("gematsu.com", NONE, "Developer interview of Gamescom 2016.")
n("pressreader.com", NONE, "Edge magazine piece of January 2017.")
n("escapistmagazine.com", NONE, "Article on the game.")
n("store.epicgames.com", NONE, "Interview about Reanimal and this game's team.")
n("steamcommunity.com", NONE, "Players' guides and a discussion. Not opened (the site asked for a pause). Missing: forum theories and player-made guides.")
n("gameuidatabase.com", NONE, "Menu screenshots. Missing: pictures of title, pause and chapter menus.")
n("interfaceingame.com", NONE, "No such page. Same gap in menu pictures.")
n("mobygames.com", NONE, "Credits list. Missing: size of the game team.")
n("neoseeker.com", NONE, "Walkthrough. Covered by other guides.")
n("dsogaming.com", NONE, "PC performance test. Missing: measured frame rates on PC.")
n("giantbomb.com", NONE, "Database page.")
n("primagames.com/?s=", NONE, "Search page of a guide site.")
n("pushsquare.com", NONE, "PlayStation review of the first game.")
n("rockpapershotgun.com", NONE, "PC review. Only its short text on OpenCritic is used.")
n("store.bandainamcoent.eu", NONE, "Soundtrack shop page, gone. Track list taken from Audiomack instead.")
n("store.sta.bandainamcoent.eu", NONE, "Music-box collector edition. Missing: its contents.")
n("vgmdb.net", NONE, "Soundtrack catalogue (discs, credits).")
n("Darq_(video_game)", NONE, "Wrong address. The right article was read (group C).")
n("store.steampowered.com/app/304430", NONE, "INSIDE shop page, behind an age question. Price and recommendation count taken from the shop data (group B).")
n("store.steampowered.com/app/2129530", NONE, "REANIMAL shop page, behind an age question. Same way out.")
n("funfare.bandainamcoent.co.jp", NONE, "Two Japanese articles. The site showed a maintenance notice. Missing: what the makers told there.")
n("appreviews/2149010", NONE, "Gave the shop's front page instead of review data. Nothing used.")
n("www.instant-gaming.com/", NONE, "The shop front page. Nothing used.")
# official
n("news.instant-gaming.com", TALK, "Owners of the free copy also got the Enhanced Edition (17 October 2025); Game Pass date of 6 January 2026.")
n("little-nightmares.com", OFF, "Official site, now about part three. Series facts and platforms only.")
n("en.bandainamcoent.eu/little-nightmares/news/", OFF, "Publisher Q&A of 23 June 2025: what the new helpers are, Switch 2, free masks and how they unlock.")
n("en.bandainamcoent.eu/little-nightmares/little-nightmares", OFF, "Official descriptions of the characters, age rating as shown, release.")
n("playstation.com/en-us/games", OFF, "Enhanced Edition features; Complete Edition = new edition plus Expansion Pass, 29.99 USD.")
n("playdigious.com/little-nightmares", OFF, "Forwards to the Google Play page: rating, downloads, in-app purchases, three player reviews, content rating.")
n("playdigious.com/games/", OFF, "Mobile release date and publisher.")
n("playdigious.com/press/", OFF, "Mobile press kit: price in euros, features, iCloud save.")
n("apps.apple.com", OFF, "iOS price, rating, size, system needs, accessibility list, player reviews.")
n("tarsier.se", OFF, "The studio's own page: around 70 people, work since 2004.")
n("audiomack.com/tobias-lilja/album/little-nightmares-original", OFF, "Track list of the main soundtrack (24), release date shown there.")
n("audiomack.com/tobias-lilja/album/little-nightmares-secrets", OFF, "Track list of the add-on soundtrack (13).")
n("esrb.org", OFF, "Age rating T with its reasons and described scenes.")
n("commonsensemedia.org", OFF, "Age advice and what parents and children write.")
# steam
n("search/?term=", STEAM, "Found the right shop page of this or a similar game.")
n("appids=424840", STEAM, "Shop data of the game.")
n("appids=2149010", STEAM, "Shop data of the Enhanced Edition: features, languages, system needs, no own price.")
n("app/2149010", STEAM, "94% of 1,080 English reviews positive.")
for a, t in [("appids=584095", "add-on or mask"), ("appids=584096", "add-on or mask"), ("appids=584097", "add-on or mask"), ("appids=640920", "add-on or mask"),
             ("appids=584090", "add-on or mask"), ("appids=584091", "add-on or mask"), ("appids=584092", "add-on or mask"), ("appids=584094", "add-on or mask"),
             ("appids=601710", "add-on or mask")]:
    n(a, STEAM, "Shop data of one add-on, mask or the soundtrack: price and release.")
for a in ["app/584095", "app/584096", "app/584097", "app/640920", "app/584090", "app/584091", "app/584092", "app/584094", "app/601710"]:
    n(a, STEAM, "Players' rating of that add-on, mask or the soundtrack.")
n("appids=304430", STEAM, "INSIDE: price, date, recommendations.")
n("appids=2129530", STEAM, "REANIMAL: price, date, recommendations.")
n("store.steampowered.com/app/", STEAM, "Rating, price and date of a similar game (file 10).")
# wiki
n("wikipedia.org/wiki/Little_Nightmares_III", WIKI, "Part three: facts and reception (file 10).")
n("wikipedia.org/wiki/Little_Nightmares_II", WIKI, "Part two: facts, scores, sales, the secret scene (files 05, 10).")
n("wikipedia.org/wiki/Little_Nightmares_(series)", WIKI, "The series and its other works.")
n("wikipedia.org/wiki/Little_Nightmares", WIKI, "Release dates, platforms, engine, plot, sales, scores (also the Metacritic figures), awards.")
n("wikipedia.org/wiki/Tarsier_Studios", WIKI, "History of the studio and head counts.")
n("wikipedia.org/wiki/", WIKI, "A similar game: facts, critics' averages, sales (file 10).")
n("pcgamingwiki.com/wiki/Little_Nightmares_Enhanced", WIKI, "Add-ons in the new edition, no microtransactions, settings.")
n("pcgamingwiki.com/wiki/Little_Nightmares", WIKI, "Engine version, resolutions, ultrawide, PC faults and fixes.")
# guides
n("powerpyx.com/?s=", GUIDE, "Search page; nothing used.")
n("powerpyx.com/little-nightmares-enhanced-complete-dlc", GUIDE, "Add-on walkthrough, collectibles; pictures.")
n("powerpyx.com/little-nightmares-enhanced-trophy", GUIDE, "Achievement guide: difficulty, one save slot, lamp count.")
n("powerpyx.com", GUIDE, "Main walkthrough, collectibles; pictures.")
n("gamesradar.com/little-nightmares-nome-statue", GUIDE, "Walkthrough by chapter with Nomes and statues; pictures.")
n("gamepressure.com/games/", GUIDE, "Facts on the Enhanced Edition. Facts only; no text or picture copied.")
n("gamepressure.com", GUIDE, "Walkthrough and facts, used to cross-check. Facts only; no text or picture copied.")
n("primagames.com/walkthrough", GUIDE, "Walkthrough and tips (lighter, saving).")
n("gameranx.com/updates", GUIDE, "Resolution and frame rate on PlayStation 4 and PS4 Pro.")
n("gameranx.com/tag", GUIDE, "Index page; nothing used beyond links.")
n("gameranx.com", GUIDE, "Achievement and collectible guide, to cross-check.")
n("rawg.io", GUIDE, "Rating spread and twelve player comments.")
# press
for key, text in [("destructoid.com", "Review, 8.5."), ("gameinformer.com/games/", "Review, 9."), ("gamesradar.com/little-nightmares-review", "Review, 4 of 5."),
                  ("pcgamer.com/little-nightmares-review", "Review, 78."), ("dualshockers.com", "Review, 9."), ("videogamer.com", "Review, 9."),
                  ("wccftech.com", "Review, 7.8."), ("slantmagazine.com", "Review: sound, clumsy moments."), ("bit-tech.net", "Review, two pages: short (2 to 3 hours), does not grow enough, likeness to Limbo and Laika films."),
                  ("worthplaying.com", "Review, 8, and large pictures."), ("pocketgamer.com", "Review of the phone version."), ("godisageek.com", "Review, 7.5."),
                  ("egmnow.com", "Review, 4 of 10: sway, buttons."), ("polygon.com/2017/4/21/15381324", "Review: sway, sound, keyboard, checkpoints."),
                  ("thexboxhub.com", "Review of the Enhanced Edition, 4 of 5."), ("opencritic.com", "Critics' average, share who recommend, short texts of many reviews."),
                  ("uploadvr.com", "Review of the VR game (file 10)."), ("cgmagonline.com", "Review of the VR game (file 10)."),
                  ("148apps.com", "Review of Very Little Nightmares (file 10).")]:
    n(key, PRESS, text)
# talk and news
n("gamedeveloper.com", TALK, "Interview with Tarsier: camera, jump and beam helpers, hide and seek, rhythm.")
n("gameinformer.com/b/features", TALK, "Interview with the narrative designer after release: mystery, monsters, story, studio names.")
n("medium.com", TALK, "Members only: just the opening could be read.")
n("gamemusic.net", TALK, "Composer's soundtrack: instruments, models, method.")
n("gamingbolt.com", TALK, "Interview before release.")
n("gamesradar.com/ahead-of", TALK, "Makers on their monsters.")
n("unrealengine.com", TALK, "Composer and makers on sound and childhood (2021).")
n("spin.com", TALK, "Makers on not calling it horror (2021).")
n("mcvuk.com", TALK, "Studio head, 2016: budget, origin of the idea, team.")
n("magzter.com", TALK, "Opening of Edge's making-of: start of the idea in 2014.")
n("moddb.com", TALK, "Studio's company page from before the release: around 45 people.")
n("nme.com", TALK, "Free on Steam until May 2021; price in pounds.")
n("pcgamer.com/games/fighting", TALK, "The Tekken case behind a wave of bad reviews in October 2024.")
n("letras.mus.br", TALK, "Composer's album list; nothing more used.")

out = OrderedDict((g, []) for g in [OFF, STEAM, WIKI, GUIDE, PRESS, TALK, NONE])
missing = []
seen = set()
for url, day, ans in rows:
    if (url, ans) in seen:
        continue
    seen.add((url, ans))
    for key, group, text in N:
        if key in url:
            if ans != "OK":
                group = NONE
            out[group].append((url, day, ans, text))
            break
    else:
        missing.append(url)

L = []
L.append("# Little Nightmares: Sources")
L.append("")
L.append("Every page fetched for this manual, with the day it was read and what came from it. All dates are 25 December 2026. \"OK\" means only that the site answered; where a page gave nothing, the last column says so. Pages that refused were not tried by another way.")
L.append("")
L.append("## Collected data (fetched once by the central collector)")
L.append("")
L.append("| Address | What came from it |")
L.append("|---|---|")
L.append("| https://store.steampowered.com/app/424840/ | Store facts: developer, publisher, price, languages, system needs, recommendations |")
L.append("| https://store.steampowered.com/news/app/424840/ | 65 announcements and patch notes; review numbers by month |")
L.append("| https://steamcommunity.com/achievements/424840 | Achievement names, texts and shares of owners |")
L.append("| https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ | Player reviews: a sample from ten equal periods, the most helpful of each; 999 positive and 1,000 negative, all read, 24 languages, 27 April 2017 to 14 December 2026. Totals: 111,024 positive, 6,129 negative |")
L.append("")
L.append("These reviews belong to the shop page of the 2017 version. The names of reviewers are not kept.")
for g, items in out.items():
    L.append("")
    L.append("## " + g)
    L.append("")
    if g == NONE:
        L.append("| Address | Read on | Answer | What it is and what is missing |")
        L.append("|---|---|---|---|")
        for url, day, ans, text in items:
            L.append("| %s | %s | %s | %s |" % (url, day, ans, text))
    else:
        L.append("| Address | Read on | What came from it |")
        L.append("|---|---|---|")
        for url, day, ans, text in items:
            L.append("| %s | %s | %s |" % (url, day, text))

L.append("")
L.append("## Seen only as search-result text (the page itself was not opened)")
L.append("")
L.append("| Fact | Where the search showed it |")
L.append("|---|---|")
L.append("| Play times of 3.5, 5 and 9 hours (HowLongToBeat) | GOG shop page |")
L.append("| Free Steam keys from Bandai Namco's shop until 17 January 2021 | gamespace.com, GameSpot |")
L.append("| Who helped the composer; music tells how alert an enemy is | The Sound Architect interview |")
L.append("")
L.append("The work shared a limited number of web searches with many other manuals; the budget ran out once during this work. Pages after that were found by links and known addresses only.")
L.append("")
L.append("## Pictures")
L.append("")
L.append("Each of the 100 pictures has its source address in `images/index.md`. They come from these pages:")
L.append("")
idx = open(os.path.join(D, "images", "index.md"), encoding="utf-8").read()
cnt = Counter()
for line in idx.splitlines():
    if line.startswith("|") and ".jpg" in line:
        m = re.findall(r"https?://[^\s|)]+", line)
        if m:
            cnt[m[-1]] += 1
L.append("| Address | Pictures |")
L.append("|---|---|")
for u, c in cnt.most_common():
    L.append("| %s | %d |" % (u, c))
L.append("")
L.append("## What could not be found")
L.append("")
L.append("| Point | Where I looked |")
L.append("|---|---|")
L.append("| Size of the game's own team | Wikipedia, studio page, ModDB, MCV, interviews; MobyGames refused |")
L.append("| How many concept pictures there are and which find opens which | All guides, reviews |")
L.append("| Income in money | Wikipedia, Steam news, press |")
L.append("| Pictures of title, pause and chapter menus | Store, press, guides; two menu databases refused or missing |")
L.append("| What the sounds of the three add-ons are like | Magazines, guides, all collected reviews; soundtrack track titles only |")
L.append("| What is sold inside the mobile app | Google Play page, Apple page, publisher's press kit |")
L.append("| Whether the checkpoints of 2025 are good enough | One review of the new edition and Gamepressure's summary; the collected player reviews belong to the old shop page |")
L.append("| Where picture 074 (the shrine with the letter) stands in the game | Guides |")
open(os.path.join(D, "12-sources.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
print("rows", len(rows), "written", sum(len(v) for v in out.values()), "without note", len(missing))
for u in missing:
    print("  ", u)
for g, v in out.items():
    print(g, len(v))
print("picture pages", len(cnt), sum(cnt.values()))
