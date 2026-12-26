# -*- coding: utf-8 -*-
# Builds 12-sources.md from _work/tmp/sources.txt (gm sources 022) plus the lists below.
import re, sys, collections

D = "D:/Omar Games/games/022-two-point-hospital/"

# (substring of address, group, what came from it)  -- first match wins
L = [
 # reference
 ("wikipedia.org/wiki/Two_Point_Hospital", "ref", "release dates, platforms, developer and publisher, sales, review aggregates, awards, history"),
 ("wikipedia.org/wiki/Two_Point_Studios", "ref", "studio founding, people, size, owner"),
 ("wikipedia.org/wiki/Theme_Hospital", "sim", "Theme Hospital facts and reception"),
 ("wikipedia.org/wiki/Two_Point_Campus", "sim", "Campus facts, sales"),
 ("wikipedia.org/wiki/Two_Point_Museum", "sim", "Museum facts, add-ons, scores"),
 ("wikipedia.org/wiki/Project_Hospital", "sim", "Project Hospital facts"),
 ("wikipedia.org/wiki/War_Hospital", "sim", "War Hospital facts and reception"),
 ("wikipedia.org/wiki/Startopia", "sim", "Startopia facts, sales, score"),
 ("wikipedia.org/wiki/Galacticare", "sim", "Galacticare facts, Gamereactor score"),
 ("pcgamingwiki.com", "ref", "PC settings, keys, save location, frame rate, widescreen, engine"),
 ("tvtropes.org", "ref", "player-written details: colour codes, numbers, rivals, radio hosts, level twists, illness names"),
 ("fandom.com", "ref", "nothing (refused)"),
 # guides
 ("ludo.guide/guide/two-point-hospital/level-2", "guide", "nothing (page missing)"),
 ("intro-and-author", "guide", "author's notes and state of the guide"),
 ("pc-version-vs-console", "guide", "differences between PC and consoles"),
 ("starting-off", "guide", "how to start a hospital"),
 ("about-two-point-hospital", "guide", "overview of the game"),
 ("important-game-concepts", "guide", "basic rules: levels, prestige, queues"),
 ("theme-hospital-vs", "guide", "comparison with Theme Hospital"),
 ("the-9-general-rules", "guide", "hospital layout rules"),
 ("tips-for-hospital-success", "guide", "play tips"),
 ("kudosh-items-do-you", "guide", "which Kudosh items to buy first"),
 ("before-you-build-staffing", "guide", "hiring before building"),
 ("staff-happiness-staff-threats", "guide", "morale and staff threats"),
 ("doctor-skills", "guide", "doctor skills"), ("assistant-skills", "guide", "assistant skills"),
 ("nurse-skills", "guide", "nurse skills"), ("common-skills", "guide", "skills every job can learn"),
 ("janitor-skills", "guide", "janitor skills"), ("staff-traits", "guide", "staff traits, including the joke traits"),
 ("building-a-better-hospital", "guide", "building rules"), ("staff-attire", "guide", "uniforms and their Kudosh prices"),
 ("training-tips", "guide", "training"), ("gp-queues", "guide", "GP queues"),
 ("expansion-strategy", "guide", "buying plots"), ("hospital-level-snowballing", "guide", "patient numbers by hospital level"),
 ("examples-in-efficiency", "guide", "efficient layouts"), ("room-prestige", "guide", "room prestige"),
 ("the-great-patient-purge", "guide", "sending patients home"), ("level-guides", "guide", "level list"),
 ("countryside-region", "guide", "countryside hospitals"), ("remix-hogsport", "guide", "R.E.M.I.X. Hogsport goals"),
 ("level-1-hogsport", "guide", "Hogsport goals"),
 ("ludo.guide/guide/two-point-hospital", "guide", "guide index, region difficulty, starting money"),
 ("basics/z4b3f9", "guide", "basics"), ("tips-for-start", "guide", "starting tips"),
 ("mission-tips", "guide", "tips per hospital, star rewards"), ("mechanics/zdb3fb", "guide", "game mechanics"),
 ("staff/zeb3fc", "guide", "staff jobs"), ("hospital-rooms", "guide", "rooms"), ("reputation/", "guide", "reputation"),
 ("patients/z9b412", "guide", "patient behaviour"), ("illnesses/zab413", "guide", "illnesses"),
 ("hospital-parameters", "guide", "hospital ratings"), ("finances/", "guide", "money, loans"),
 ("epidemics/", "guide", "epidemics"), ("why-my-patients-die", "guide", "causes of death"),
 ("invest-in-marketing", "guide", "marketing"), ("upgrade-medical-equipment", "guide", "machine upgrades"),
 ("train-employees", "guide", "when to train"), ("pace-of-research", "guide", "research speed"),
 ("trophies-and-achievements", "guide", "trophies"), ("controls/z6b400", "guide", "controls"),
 ("gamepressure.com/two-point-hospital/", "guide", "guide index"),
 ("nerdsandscoundrels", "guide", "rooms with required and optional objects, unlocks per star, illness lists per level, VIP rewards"),
 ("supercheats", "guide", "nothing (refused)"),
 ("duckworth-upon-bilge", "guide", "PC Gamer tips: Duckworth rules and tricks"),
 ("overgrowth-beat", "guide", "Overgrowth plot goals"),
 ("magicgameworld", "guide", "career goals list"),
 ("prodigygamers", "guide", "illnesses and their cure rooms"),
 ("yekbot", "guide", "nothing (page missing)"),
 ("web.archive.org/web/2022/https://segmentnext.com", "guide", "archived copy of a gone guide page: star goals"),
 ("web.archive.org/web/2019/https://segmentnext.com", "guide", "archived copy of a gone guide page: star goals"),
 ("web.archive.org/cdx", "guide", "list of the archived copies of the gone guide pages"),
 ("segmentnext", "guide", "page gone (410); the archived copy was read where one was found"),
 ("web.archive.org", "guide", "nothing (archive fetch failed)"),
 ("ldby09", "guide", "nothing (refused)"),
 ("trueachievements", "guide", "nothing (refused)"),
 ("paperblog", "guide", "Hogsport star goals and rewards"),
 ("neoseeker", "guide", "nothing (robots.txt does not allow it)"),
 ("gamefaqs", "guide", "nothing (refuses programs)"),
 ("psnprofiles", "guide", "nothing (refuses programs)"),
 ("fanatical.com", "guide", "nothing (page needs JavaScript)"),
 ("guide-tips-increase-cure-rate", "guide", "cure rate, illness difficulty, machine upgrade prices"),
 ("best-kudosh-items", "guide", "Kudosh items and prices"), ("all-dlcs-ranked", "guide", "add-on rooms and opinions"),
 ("diagnosis-rooms", "guide", "diagnosis rooms and prices"), ("avoid-bankruptcy", "guide", "bankruptcy, research money, loans"),
 ("rooms-build-first", "guide", "first rooms"), ("games-like-two-point", "sim", "similar games list"),
 ("beginner-tips", "guide", "beginner tips"), ("tag/two-point-hospital", "guide", "list of TheGamer articles (index only)"),
 ("galacticare-vs", "sim", "comparison of Galacticare with this game"),
 ("best-two-point-game", "sim", "ranking of the three Two Point games"),
 ("increase-hospital-value", "guide", "how hospital value is counted"),
 ("raise-staff-morale", "guide", "morale"), ("monobeasts", "guide", "monobeasts"),
 ("sandbox-mode-impressions", "guide", "sandbox impressions"), ("most-profitable-layouts", "guide", "layouts"),
 ("sonic-items", "guide", "Sonic items"), ("making-kudosh", "guide", "Kudosh sources, awards ceremony"),
 ("training-tips-trivia", "guide", "training room, guest trainer prices, traits"),
 ("best-mods", "guide", "mods and what players miss"),
 ("gamerguides", "guide", "the 61 achievements with conditions"),
 ("thegamer.com", "guide", "tips"),
 # press reviews
 ("pcgamer.com/two-point-hospital-review", "press", "review, 87: play loop, interface, sameness of missions, prices"),
 ("gamespot", "press", "nothing (refused)"),
 ("gamesradar.com/two-point-hospital", "press", "review, 5/5: look, learning curve, announcer"),
 ("gameinformer", "press", "review, 7.5: opening, repetition, soundtrack"),
 ("gamerevolution", "press", "nothing (refused)"),
 ("shacknews.com/article/107006", "press", "review, 9/10: radio, building frustrations (the older address of the same review was also read)"),
 ("metro.co.uk", "press", "nothing (robots.txt forbids)"),
 ("hardcoregamer", "press", "nothing (page missing)"),
 ("bit-tech", "press", "review: animation, look, announcer lines, jazz, training cost"),
 ("godisageek.com/reviews/two-point-hospital-review", "press", "review: opening, staff behaviour, difficulty"),
 ("newsweek", "press", "review: humour, time lost"),
 ("2020/02/21/two-point-hospital-console", "press", "console review, 8/10: controls, frame rates, handheld text"),
 ("thesixthaxis.com/2020/02/2", "press", "nothing (guessed address, page missing)"),
 ("windowscentral", "press", "Xbox review: gamepad, price, hard to see why a hospital fails"),
 ("videogameschronicle", "press", "nothing (refused)"),
 ("nintendoworldreport", "press", "Switch review, 10/10: controls, goals"),
 ("118773", "press", "PS4 review, 9/10: controls, AI, item hover"),
 ("118021", "press", "nothing used (the address led to another article)"),
 ("empireonline", "press", "nothing (robots.txt forbids)"),
 ("ungeek", "press", "Speedy Recovery review, 7/10: ambulances"),
 ("a-stitch-in-time-review", "press", "A Stitch in Time review, 7.5"),
 ("pebberly-island-review", "press", "Pebberley Island review (God is a Geek): levels, announcer line"),
 ("jumpdashroll", "press", "Bigfoot and Pebberley review, 8/10: level-by-level play"),
 ("gamewatcher.com/reviews/two-point-hospital-review/13108", "press", "Pebberley Island review, 8.5: what each level changes"),
 ("pcworld", "press", "review: humour, monobrow, wish for one great hospital"),
 # interviews and developer
 ("mcvuk", "dev", "making-of: team, style, traits, interface work"),
 ("gamedeveloper.com", "dev", "design aims, naive style, no punishment"),
 ("retronauts", "dev", "interview 2018: no design documents, choosing subjects, ghosts"),
 ("shacknews.com/article/150023", "dev", "10th anniversary interview: Hospital against Museum"),
 ("unity.com", "dev", "technology of the series"),
 ("2018/04/24", "dev", "interview on illnesses, humour rules, patient behaviour"),
 ("first-of-many-throwback", "dev", "interview January 2018: cures first, clay look, crowd size"),
 ("hands-on-theme-hospital", "dev", "preview: first level, radio"),
 ("techraptor", "dev", "preview interview"),
 ("gamesindustry.biz", "dev", "nothing (robots.txt forbids)"),
 ("audient.com", "dev", "nothing (page missing)"),
 ("pcgamesn", "dev", "nothing (robots.txt forbids): personalities developer diary"),
 ("shacknews.com/article/108597", "dev", "interview: why sandbox mode was made"),
 ("prison-architect-gave-us", "dev", "interview: Prison Architect as influence"),
 # official and store
 ("steam/achievements", "official", "achievements"),
 ("twopointhospital.com", "official", "official site (leads to the studio's store page)"),
 ("wiki.twopointstudios", "official", "nothing (leads to a document that programs cannot read)"),
 ("speedy-recovery", "official", "nothing (refused)"),
 ("the-studio/about", "official", "studio facts"),
 ("games/two-point-hospital", "official", "official game page"),
 ("full-health-collection", "official", "Full Health Collection contents"),
 ("twopointstudios.com/en/news", "official", "news list"),
 ("the-studio/news", "official", "old news pages"),
 ("support.sega", "official", "nothing (robots.txt unreachable)"),
 ("store.epicgames", "official", "nothing (refused)"),
 ("segaretro", "ref", "nothing (bot check page, left alone)"),
 ("appids=2185060&cc=us", "sim", "US list price of Two Point Museum"),
 ("appids=1649080&cc=us", "sim", "US list price of Two Point Campus"),
 ("appids=868360&cc=us", "sim", "US list price of Project Hospital"),
 ("appids=494730&cc=us", "sim", "US list price of Galacticare"),
 ("appids=233450&cc=us", "sim", "US list price of Prison Architect"),
 ("appids=600480&cc=us", "sim", "US list price of Megaquarium"),
 ("appids=1553000&cc=us", "sim", "US list price of War Hospital"),
 ("appids=493340&cc=us", "sim", "US list price of Planet Coaster"),
 ("&cc=us&l=english&filters=price_overview", "store", "US list price of the add-on"),
 ("app/1096580/?cc=us", "store", "US price of the Full Health Collection bundle"),
 ("api/appdetails", "store", "add-on screenshots and text (pictures)"),
 ("966690", "store", "Bigfoot add-on: price, date, levels, illnesses"),
 ("1035020", "store", "Retro Items Pack: items, price"),
 ("1096580", "store", "Close Encounters add-on"),
 ("1196150", "store", "Off the Grid add-on"),
 ("1376920", "store", "Fancy Dress Pack"),
 ("1440200", "store", "free Zombie costume"),
 ("1003310", "store", "Pebberley Island add-on"),
 ("1377080", "store", "Culture Shock add-on"),
 ("1498090", "store", "A Stitch in Time add-on"),
 ("1901750", "store", "Speedy Recovery add-on"),
 ("1144500", "store", "Exhibition Items Pack"),
 ("1424940", "store", "free SEGA 60th items"),
 ("1257570", "store", "soundtrack: artists, track list"),
 ("steampowered.com/app/1649080", "sim", "Two Point Campus store facts"),
 ("steampowered.com/app/2185060", "sim", "Two Point Museum store facts"),
 ("steampowered.com/app/868360", "sim", "Project Hospital store facts"),
 ("steampowered.com/app/494730", "sim", "Galacticare store facts"),
 ("steampowered.com/app/233450", "sim", "Prison Architect store facts"),
 ("steampowered.com/app/600480", "sim", "Megaquarium store facts"),
 ("steampowered.com/app/493340", "sim", "Planet Coaster store facts"),
 ("steampowered.com/app/1553000", "sim", "War Hospital store facts"),
 ("steampowered.com/search", "sim", "search for the store page of a similar game"),
 ("two-point-campus-review", "sim", "PC Gamer on Campus"),
 ("two-point-museum-review", "sim", "PC Gamer on Museum (GamesRadar page missing)"),
 ("rockpapershotgun", "sim", "nothing (robots.txt forbids)"),
 ("vice.com", "sim", "Vice on Project Hospital"),
 ("project-hospital-review", "sim", "nothing (page missing)"),
 ("war-hospital-review", "sim", "nothing (page missing)"),
 ("prison-architect-review", "sim", "PC Gamer on Prison Architect"),
 ("megaquarium-review", "sim", "PC Gamer on Megaquarium"),
 ("planet-coaster-review", "sim", "PC Gamer on Planet Coaster"),
 ("galacticare-review", "sim", "nothing (page missing)"),
 ("there-should-be-more-strategy-games-like-war-hospital", "sim", "PC Gamer on War Hospital"),
 ("steamcommunity.com/app/535930/discussions", "ref", "nothing (site paused): discussions and patch notes 1.01 and later not read"),
]

rows = []
for line in open(D + "_work/tmp/sources.txt", encoding="utf-8"):
    m = re.match(r"\|\s*(https?://\S+)\s*\|\s*([\d-]+)\s*\|\s*(\w+)\s*\|", line)
    if m:
        rows.append(m.groups())

GROUPS = [("official", "Official sites"), ("store", "Store pages of add-ons (Steam)"), ("ref", "Reference and community pages"),
          ("guide", "Guides and wikis"), ("press", "Press reviews of this game and its add-ons"),
          ("dev", "Interviews and developer pages"), ("sim", "Pages for the similar games (file 10)")]
got = collections.defaultdict(list)
seen = set()
unknown = []
for url, date, answer in rows:
    key = (url, answer)
    if key in seen:
        continue
    seen.add(key)
    for sub, g, what in L:
        if sub in url:
            if url.startswith("https://web.archive.org") and answer != "OK":
                what = "nothing (the archive answered with an error)"
            got[g].append((url, date, answer, what))
            break
    else:
        unknown.append(url)
        got["ref"].append((url, date, answer, "UNSORTED"))

out = []
out.append("# Two Point Hospital: sources\n")
out.append("Every page fetched for this manual, with the date read, the answer of the site and what came from it. All reading was done on 2026-12-25 with the team's shared fetch tool, which obeys robots.txt and stops where a site refuses. \"Answer\" is OK, REFUSED, MISSING, PAUSED or FAILED. Saved copies of the pages lie in `_work/pages/`.\n")
out.append("**Short names used in files 01 to 09:** LG = Ludo guide (ludo.guide); GP = gamepressure; NS = Nerds & Scoundrels; TG = TheGamer; TVT = TV Tropes; SN = SegmentNext star goals (the pages are gone; read in their archived copies at web.archive.org); PCWorld, PC Gamer and so on = the press reviews below; N and P numbers = Steam reviews (negative, positive) in `_work/reviews/`; \"picture 016\" = `images/016-...jpg`.\n")
out.append("## Collected centrally (not fetched page by page)\n")
out.append("| Address | What came from it |\n|---|---|")
out.append("| https://store.steampowered.com/app/535930/ (store interface) | name, developer, publisher, date, price, languages, Metacritic, add-on numbers, review counts per month |")
out.append("| https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ | 32,463 positive and 2,838 negative reviews on Steam; a sample from ten periods: 1,085 negative (1,043 usable) and 1,000 positive (998 usable), all read |")
out.append("| https://store.steampowered.com/news/app/535930/ | 108 announcements and patch notes |")
out.append("| https://steamcommunity.com/achievements/535930 | achievement names and how many players have them |")
out.append("| https://steamcommunity.com/app/535930 | players online (1,360 at 00:26 PC time) |\n")
for g, title in GROUPS:
    if not got[g]:
        continue
    out.append("## " + title + "\n")
    out.append("| Address | Read | Answer | What came from it |\n|---|---|---|---|")
    for url, date, answer, what in got[g]:
        out.append("| %s | %s | %s | %s |" % (url, date, answer, what))
    out.append("")
out.append("""## Pictures

The 100 pictures in `images/` came from the official store pages (game and add-ons, through the store's own interface), from press reviews and from guide pages. `images/index.md` gives the source address of every picture.

## What is missing because pages refused or are gone

| Not available | What is therefore missing |
|---|---|
| Fandom wiki (refused), SuperCheats (refused) | full tables of rooms, illnesses and items; some add-on illnesses have no short description or pack in file 02 |
| TrueAchievements, Epic, PSNProfiles, GameFAQs, Neoseeker and ldby09 (refused); SegmentNext has no pages for the packs from Close Encounters on | the star goals of the packs from Close Encounters on, except two single stars read off pictures |
| Steam discussions (paused) | patch notes for versions 1.01 to 1.09 and player threads |
| Studio page on Speedy Recovery (refused) | that add-on rests on the Steam page and one review |
| GameSpot, GameRevolution, Metro, VideoGamesChronicle, Empire, Hardcore Gamer | more press voices |
| gamesindustry.biz, PCGamesN, audient.com | further developer interviews and the personalities developer diary |
| Fanatical blog (needs JavaScript), SEGA support, SegaRetro | extra illness lists and background facts |

Web searches were used only to find pages.

Also not found anywhere: how often each illness appears, the formula behind "profit factor", a full price list of every item, the exact rules of staff happiness decline, and the age rating text of boards other than ESRB and PEGI.

## Not used

IGN, Eurogamer, GOG, StrategyWiki and YouTube are known to refuse programs and were not tried. No video was watched or downloaded.
""")
open(D + "12-sources.md", "w", encoding="utf-8", newline="\n").write("\n".join(out))
print("rows", len(rows), "unique", len(seen), "unknown", len(unknown))
for u in unknown:
    print("  ", u)
