import sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path("D:/Omar Games/games/009-viscera-cleanup-detail")
E = {}          # file -> list of (old, new)
L = {}          # file -> list of (line prefix, new line)
def e(f, old, new): E.setdefault(f, []).append((old, new))
def line(f, prefix, new): L.setdefault(f, []).append((prefix, new))

f = "00-overview.md"
e(f, "1.5 h per level by the game's own estimate, 2 to 5 h in truth; everything 70 to 100 h (guess from reviews) | Just Adventure 2017, P198, P423 |",
     "1.5 h per level on average by the game's own figure (each level lists its own, about 1 to 3 h), 2 to 5 h in truth; everything 70 to 100 h (guess from reviews) | Just Adventure 2017, P315, P198, P423, P457 |")
e(f, "month averages 100 to 400 since 2015", "monthly averages about 100 to 400 since August 2015 (59 to 96 from January to July 2015)")
e(f, "about 72 to 93% in autumn 2026", "88 to 93% from September to November 2026, 72% in December 2026 (to the 25th, 37 of 51)")
e(f, "wipe three to eight times", "wipe three to five times")
e(f, "The whole game (20 to 100 hours, guess from reviews):", "The whole game (70 to 100 hours for everything, guess from reviews):")

f = "01-gameplay.md"
e(f, "It holds 21 units, a bucket takes 100, one wipe cleans a circle of 48 engine units (IndieDB, page of a player's mod, 2026-10-07): a bucket is good for nearly five full mops. In thick blood that means three to five strokes per mop and three to four rinses per bucket (N836, N842).",
     "In thick blood it is full after three to five strokes (N836, N842), and a bucket rinses it three to four times (N836). The exact capacities are not confirmed: only the page of a player's mod, made with an AI by its author's own account, gives inner values (mop 21, bucket 100, cleaning radius 48; IndieDB, 2026-10-07), and nothing independent supports them.")
e(f, "Different dirt fills the mop at a different rate (Japanese wiki: 500 ml human blood, 200 ml alien blood, 300 ml spittle; unclear if official).",
     "The Japanese wiki says one go of the mop takes up a fixed amount: 500 ml of human blood, 200 ml of alien blood, 300 ml of spittle (unclear if official).")
e(f, "One level: 1.5 h by the game's estimate, 2 to 5 h in truth.", "One level: 1.5 h on average by the game's figure (Just Adventure), 2 to 5 h in truth.")

f = "02-content.md"
e(f, "| wipes; second button hits | soaks 21 units, then smears |", "| wipes; second button hits | full after three to five strokes in thick blood (N836, N842), then smears |")
e(f, "clock runs, score shown at once, no office;", "clock, score and par time in the top right corner, score shown at once, no office;")
e(f, "take the special radio from the mine into another level |", "take the special radio from the mine into another level and turn it on there |")
e(f, "switch off the radio while it plays loud (solo) |", "switch off the radio while it plays loud in zero gravity (solo) |")
e(f, "| wood chipper, golden key (in the kitchen)", "| wood chipper; fireplace in the cabin behind the main house (since v1.135, April 2019, only what is burnt there counts as incinerated on the report, not what goes into the chipper; G2, patch notes); golden key (in the kitchen)")

f = "03-progression-and-economy.md"
e(f, "| 1.5 h by the game's own estimate, 2 to 5 h in truth | P423, P457, Just Adventure 2017 |",
     "| 1.5 h on average by the game's own figure, each level lists its own (about 1 to 3 h); 2 to 5 h in truth | P315, P423, P457, Just Adventure 2017 |")
e(f, "100 to 400 people play at any hour, every month since 2015;",
     "in every month since August 2015 about 100 to 400 people were in the game at once on average (59 to 96 from January to July 2015);")

f = "04-art-and-look.md"
e(f, "With a full mop the wall shows pale smears instead of a clean stripe (015-core-sample-smear-result.jpg).",
     "Half-wiped blood stays on the floor as pale pink smears (096-athenas-wrath-arm-outline.jpg, left side), and players report that a full mop spreads blood around instead of taking it up (N836).")
line(f, "- **Monsters** are only exhibits or corpses",
     "- **Monsters** are mostly exhibits or corpses (036-cryogenesis-creature-tank.jpg), but some dangers are alive: the sand creature in the mine swallows janitors, laser sharks in The Vulcan Affair eat swimmers (their pool: 076-vulcan-affair-shark-pool.jpg), and there are man-eating plants in Hydroponic Hell and a pit monster in Penumbra (01, 02). Of the four alien species, three are the same model in other colours and skins (TV Tropes, 2026-12-25), which players noticed (P370).")
e(f, "No energy bar, no map, no counter, no cross.",
     "No energy bar, no map, no counter, no cross; only the speed mode puts a clock, the score and the par time in the top right corner (101-speedrun-clock-score-par.jpg).")

f = "06-sound-and-music.md"
line(f, "| Wrong sound of the bucket or bin machine |", None)
e(f, "Subtitles are not needed because nobody speaks; written signs or warnings for deaf players were not found.",
     "The main game has no spoken lines; the Shadow Warrior level does (see above), and its store page, like that of the main game, ticks English audio but no subtitles (Steam, 2026-12-25). Written signs or warnings for deaf players were not found.")

f = "07-controls-and-interface.md"
e(f, "two Steam guides, texts read from pictures, reviews.", "three Steam guides, a Steam forum thread, texts read from pictures, reviews.")
e(f, "a thin aiming circle can be switched on, and the speed mode adds a clock.",
     "a thin aiming circle can be switched on, and the speed mode adds three figures in the top right corner: a running clock, the score and the par time.")
line(f, "| ~ | console of the engine:",
     "| ~ | console of the engine: `fly` (move through the air instead of using the lift, N371), `DebugShowViscera` (typed with the sniffer in hand, it marks the mess still left, P585), `killnearestmess` (by its name it removes the nearest mess; guess) | players use it to get out of dead ends; since v0.33 (September 2014) `fly` and `killnearestmess` are blocked in speed mode (patch notes) |")
line(f, "Official full support. Start joins a split screen;",
     "Official full support. Default buttons of an Xbox 360 pad as one player copied them from the game's file `udkinput.ini` (Steam forum, 30 June 2018); a Steam guide to the Shadow Warrior level gives the same direction pad and uses the bumpers and triggers in the same way (guide 1142536711).\n"
     "\n"
     "| Button | Does |\n"
     "|---|---|\n"
     "| Left stick, right stick | walk, look (the guide names the sticks the other way round) |\n"
     "| A | jump |\n"
     "| X | pocket computer (tool slot 5) |\n"
     "| Y | drop the tool |\n"
     "| B | throw (since v1.145, 2021; before that \"change posture\") |\n"
     "| LB, RB | previous and next tool |\n"
     "| Direction pad up, down, right, left | mop, hands, sniffer, broom |\n"
     "| Right trigger | main action: wipe or sweep, take with the hands, switch the sniffer's mode (guide) |\n"
     "| Left trigger | second action: put the held thing down (guide) |\n"
     "| Right stick pressed | talk |\n"
     "| Back, Start | score list, menu; in split screen Start also joins |\n"
     "| Walk slowly | not found: not among these bindings, nor in the guide, PCGamingWiki or the patch notes |\n"
     "\n"
     "In the pocket computer the triggers are used, not the bumpers (v1.091). All players in split screen need a pad, even if one uses mouse and keyboard (PCGamingWiki). Weak points from reviews: the pad picks the wrong tool (N664), tools of two players switch at random (N785), it \"lacks the accuracy to clean stuff fast\" (P225), forms and menus are \"maddening\" with it (N664); a player with arthritis could not share pad and keyboard as other games allow (N505). One player prefers it because the mouse is too quick for his eyes (P416).")
line(f, "**Speed mode:** the time allowed stands",
     "**Speed mode:** three figures stand in the top right corner: the running clock in white, the score so far in red and the par time in yellow (101-speedrun-clock-score-par.jpg; Steam guide 332986059 says the par time is read there).")
e(f, "| Subtitles | not needed; only the Shadow Warrior level speaks |", "| Subtitles | none ticked on the store page (Steam, 2026-12-25); only the Shadow Warrior level speaks |")

f = "08-what-players-liked.md"
e(f, "| PC Gamer, column on playing together |", "| PC Gamer, Now Playing column on playing together (no date on the page as read) |")

f = "09-what-players-disliked.md"
e(f, "(mop 21, bucket 100 units of dirt, inner numbers as a player's mod page gives them; IndieDB, 2026-10-07)",
     "(in thick blood three to five strokes per mop, N836, N842, and three to four rinses per bucket, N836)")
e(f, "(RuneStorm news, 2024-02-26; file 10, number 12).",
     "(RuneStorm news, 2024-02-26; file 10, number 12). One player's way out is a cheat: `DebugShowViscera` in the console, with the sniffer in hand, marks what is left (P585).")
e(f, "there is little reason to clean the same place again (P198).", "there is little reason to clean the same place again (P198, P457).")

f = "10-similar-games.md"
e(f, "| Goblin Cleanup | early access, September 2025 | not found | not found (RAWG page has one rating) |",
     "| Goblin Cleanup | early access, September 2025 | 19.99 (9.99) | 87% of 1,694 (all reviews) |")

f = "12-sources.md"
e(f, "PCGamingWiki, two Steam guides, WeMod and Vandal (achievements)", "PCGamingWiki, three Steam guides, a Steam forum thread, WeMod and Vandal (achievements)")
line(f, "| https://steamcommunity.com/sharedfiles/filedetails/?id=670115376",
     "| https://steamcommunity.com/sharedfiles/filedetails/?id=670115376 (report cheat sheet, last change 2024-09-14; \"G2\") | dead, casings, bullet holes and incident kinds per level, causes of death, the report form (02, 05, 07) |\n"
     "| https://steamcommunity.com/sharedfiles/filedetails/?id=1142536711 (guide to the Shadow Warrior level) | gamepad buttons (07) |\n"
     "| https://steamcommunity.com/app/246900/discussions/1/1728701877489883420/ (forum thread \"Xbox controller button mapping\", 30 June 2018) | default pad bindings from udkinput.ini (07) |")
e(f, "| https://www.runestorm.com/visceragame/vulcan, /horror, /santa, /shadowwarrior |",
     "| https://www.runestorm.com/visceragame/vulcan; https://www.runestorm.com/visceragame/horror; https://www.runestorm.com/visceragame/santa; https://www.runestorm.com/visceragame/shadowwarrior |")
I = "https://www.indiedb.com/games/viscera-cleanup-detail"
e(f, "| https://www.indiedb.com/games/viscera-cleanup-detail and its /news, /articles, /images |",
     f"| {I}; {I}/news; {I}/articles; {I}/images; {I}/images/december-04-v0203 |")
line(f, "| .../news/viscera-cleanup-detail-alpha;",
     f"| {I}/news/viscera-cleanup-detail-alpha; {I}/news/viscera-cleanup-detail-alpha-v014-update; {I}/news/viscera-cleanup-detail-alpha-v015-fixes; {I}/news/viscera-cleanup-detail-alpha-v020-with-pre-orders; {I}/news/v024-now-alpha-now-available-with-pre-orders | what each alpha brought |")
line(f, "| .../news/future-plans-for-vcd;",
     f"| {I}/news/future-plans-for-vcd; {I}/news/viscera-ketchup-progress-report-2; {I}/news/vcd-progress-report-august-22 | plans that were kept or dropped, thoughts on screens in the world |")
line(f, "| .../news/greenlit;",
     f"| {I}/news/greenlit; {I}/news/totalbiscuit-many-more-viscera-cleanup-videos; {I}/news/janitor-character-greenlight-top-100 | how it became known |")
line(f, "| .../downloads/viscera-cleanup-detail-alpha-v01;",
     f"| {I}/downloads/viscera-cleanup-detail-alpha-v01; {I}/downloads/viscera-cleanup-detail-alpha-v012-with-co-op | first controls, co-op |")
line(f, "| .../downloads/balanced-mod-for-vcd |",
     f"| {I}/downloads/balanced-mod-for-vcd | unconfirmed inner values of mop and bucket (a player's mod, made with an AI; marked so in 01) |")
e(f, "| https://www.pcgamer.com/uk/bonding-over-gibs-in-viscera-cleanup-detail | playing with friends |",
     "| https://www.pcgamer.com/uk/bonding-over-gibs-in-viscera-cleanup-detail (Now Playing column, no date on the page as read) | playing with friends |")
line(f, "| https://www.pcgamer.com/viscera-cleanup-detail-hits-early-access",
     "| https://pcgamer.com/viscera-cleanup-detail-hits-early-access-fulfills-your-compulsive-cleaning-fantasies; https://www.pcgamer.com/viscera-cleanup-detail-exits-steam-early-access; https://www.pcgamer.com/viscera-cleanup-detail-shadow-warrior-lets-you-clean-up-your-own-mess/; https://www.pcgamer.com/runestorm/ | dates, prices, tone |")
e(f, "| https://kotaku.com/games/viscera-cleanup-detail-shadow-warrior; .../viscera-cleanup-detail-2;",
     "| https://kotaku.com/games/viscera-cleanup-detail-shadow-warrior; https://kotaku.com/games/viscera-cleanup-detail-2;")
e(f, "https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/VisceraCleanupDetail and .../ShoutOut/VisceraCleanupDetail",
     "https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/VisceraCleanupDetail; https://tvtropes.org/pmwiki/pmwiki.php/ShoutOut/VisceraCleanupDetail")
W = "https://wikiwiki.jp/vcdjpn/"
line(f, "| https://wikiwiki.jp/vcdjpn/ and its pages",
     f"| {W}; {W}%E5%88%9D%E5%BF%83%E8%80%85%E3%82%AC%E3%82%A4%E3%83%89 (beginners); {W}%E3%82%A2%E3%82%A4%E3%83%86%E3%83%A0 (items); {W}%E3%83%9E%E3%83%83%E3%83%97 (maps); {W}Tips; {W}%E3%82%88%E3%81%8F%E3%81%82%E3%82%8B%E8%B3%AA%E5%95%8F (questions); {W}%E5%8A%B9%E7%8E%87%E7%9A%84%E3%81%AA%E6%8E%83%E9%99%A4%E6%96%B9%E6%B3%95 (efficient cleaning); {W}%E3%83%9E%E3%83%AB%E3%83%81%E3%83%97%E3%83%AC%E3%82%A4 (playing together, empty) | exact rules, par times, client mottos, level tips, welder and mop tricks |")
S = "https://store.steampowered.com/app/"
line(f, "Steam store pages /app/ 1040200",
     "; ".join(f"{S}{n}/" for n in (1040200, 1290000, 2968420, 613100, 1190970, 1161580, 522210, 233720, 3241660, 1135690, 1966720, 996770, 2748340)) + " and https://rawg.io/games/goblin-cleanup: descriptions, prices, scores.")

f = "images/index.md"
line(f, "| 015-core-sample-smear-result.jpg |",
     "| 015-core-sample-smear-result.jpg | effect | Core Sample: two dead in red protective suits lie against the blood-spattered core wall, the mop head, stained dark red, is held over the splashed floor, and the floor to the right is clean and white. | The edge between splashed and clean floor runs through the picture, so the reward is always in sight; red suits against white show the dead at once. | https://steamcommunity.com/sharedfiles/filedetails/?id=3454830099 |")
e(f, "the vending machine, the pocket computer or the report forms.",
     "the vending machine, the pocket computer or the report forms (the Japanese wiki has only 95-pixel icons of the vending machine, pocket computer and clocking machine).")

bad = 0
for name in sorted(set(E) | set(L)):
    p = ROOT / name
    text = p.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in text else "\n"
    done = 0
    for old, new in E.get(name, []):
        n = text.count(old)
        if n != 1:
            print("FAIL", name, n, old[:90]); bad += 1; continue
        text = text.replace(old, new); done += 1
    for prefix, new in L.get(name, []):
        rows = text.split(nl)
        hit = [i for i, r in enumerate(rows) if r.startswith(prefix)]
        if len(hit) != 1:
            print("FAIL line", name, len(hit), prefix[:90]); bad += 1; continue
        if new is None:
            del rows[hit[0]]
        else:
            rows[hit[0]] = new.replace("\n", nl)
        text = nl.join(rows); done += 1
    p.write_bytes(text.encode("utf-8"))
    print(name, done, "changes")
print("failures:", bad)
