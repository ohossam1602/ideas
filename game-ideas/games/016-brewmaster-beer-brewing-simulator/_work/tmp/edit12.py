import io
p = r"D:\Omar Games\games\016-brewmaster-beer-brewing-simulator\12-sources.md"
t = io.open(p, encoding="utf-8").read()

def rep(old, new):
    global t
    n = t.count(old)
    assert n == 1, (n, old[:80])
    t = t.replace(old, new)

rep("| https://en.wikipedia.org/wiki/Brewmaster:_Beer_Brewing_Simulator | Engine, dates, summary (second source for the main facts) |",
    "| https://en.wikipedia.org/wiki/Brewmaster:_Beer_Brewing_Simulator | Engine, dates, summary (second source for the main facts), list of critics |\n"
    "| https://www.derstandard.at/story/2000139588630/brewmaster-ist-ein-spiel-in-dem-man-sein-eigenes-bier | Austrian review: only headline and introduction could be read (consent wall) |\n"
    "| https://gamesradar.com/brewmaster-is-a-beer-brewing-game-coming-next-year | Report on the announcement (2021) |\n"
    "| https://gamegrin.com/directory/game/brewmaster-beer-brewing-simulator/about | Release dates and the verdict line of the GameGrin review |")
rep("| https://steamcommunity.com/sharedfiles/filedetails/?id=3333338874 | Guide with the names of jobs, companies and contests (2024-09-25) |",
    "| https://steamcommunity.com/sharedfiles/filedetails/?id=3333338874 | Guide with the names of jobs, companies and contests (2024-09-25) |\n"
    "| https://steamcommunity.com/sharedfiles/filedetails/?id=2871251941 | Russian guide to all achievements (October 2022) and its comments: the letter chains, what each opens, contests, reputation, finer brewing rules |\n"
    "| https://www.dekudeals.com/items/brewmaster-beer-brewing-simulator-switch?format=digital | HowLongToBeat figures (2.5 and 90 hours), download size, lowest price |")
start = t.index("## 6. Pictures")
end = t.index("## 7. Pages that refused or were gone")
t = t[:start] + """## 6. Pictures

Each of the 79 pictures is named with its page in `images/index.md`.

| From | Pictures |
|---|---|
| Studio's game page and blog, publisher's page, Steam store | 40 |
| Press (Game Rant, Play Watch Read, TheXboxHub, TechRadar, GameGrin, CGMagazine, Gamepressure) | 13 |
| vgtimes.ru (older official pictures) | 5 |
| Players on the Steam community (screenshot pages, addresses in `images/index.md`) | 21 |

""" + t[end:]
rep("| https://howlongtobeat.com/?q=Brewmaster%20Beer%20Brewing%20Simulator | Refused | Measured playing time; replaced by reviews, SteamSpy and RAWG |",
    "| https://howlongtobeat.com/?q=Brewmaster%20Beer%20Brewing%20Simulator | Refused | Nothing lost: its figures are shown by Deku Deals |\n"
    "| https://www.gamestar.de/artikel/brewmaster-simulation-bier-brauen,3385120.html | Refused | German review; Wikipedia sums it up as praise for detail and calm |\n"
    "| https://www.pastemagazine.com/drink/craft-beer/brewmaster-homebrewing-simulator-game-coming-to-consoles-and-pc | Not found | A report on the announcement |")
rep("- The full ladder of ranks.", "- Whether there are ranks between the five that are named.\n- Which goal belongs to which letter, and whether a scene follows the last job.")
rep("- The web search budget of the whole team was used up at 01:36, so later questions could be answered only from pages that were already known.",
    "- The web search budget of the whole team was used up at 01:36 on the first night; three searches were made later in the morning.")
io.open(p, "w", encoding="utf-8", newline="\n").write(t)
print("ok")
