B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
JOBS = [
    ("00-overview.md",
     "8.74 USD on sale on Switch | store pages |",
     "8.74 USD on sale on Switch | Steam store interface (US) and SteamSpy; PlayStation; Nindie Spotlight |"),
    ("12-sources.md",
     "Steam showed the store pages of other games with regional prices, so US prices are taken from SteamSpy.",
     "Steam's web pages showed regional prices (12.49 and 2.49 for this game), so US prices are taken from the store interface (this game, `_work/steam/store.md`) and from SteamSpy."),
    ("12-sources.md",
     "Player guide to all achievements: eleven trainings, four more call names, people who can walk follow orders, water per call |\n",
     "Player guide to all achievements: eleven trainings, four more call names, people who can walk follow orders, water per call |\n| https://steamcommunity.com/sharedfiles/filedetails/?id=3460400606 | A player's screenshot, not kept (it shows a player's name): the advertising panel with \"free drinks\" at a burning kiosk |\n"),
]
for f, old, new in JOBS:
    p = B + f
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    print(f, n, old[:40])
    if n == 1:
        open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
