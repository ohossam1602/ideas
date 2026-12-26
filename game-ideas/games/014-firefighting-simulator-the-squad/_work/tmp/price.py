B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
JOBS = [
    ("00-overview.md",
     "| Price | 24.99 USD | 34.99 USD at release, now 17.99 USD; season pass and packs |",
     "| Price | 24.99 USD | 34.99 USD (at half price when read); season pass and packs |"),
    ("00-overview.md",
     "Sources: Steam pages, SteamCharts, OpenCritic, TheXboxHub",
     "Sources: Steam pages, SteamSpy, SteamCharts, OpenCritic, TheXboxHub"),
    ("03-progression-and-economy.md",
     'Ignite: 34.99 USD at release, 17.99 USD after fifteen months; a "Year 1 Edition" (25.99 USD) and eight paid packs',
     'Ignite: 34.99 USD (SteamSpy; at half price when read); a "Year 1 Edition" with eight paid packs'),
    ("10-similar-games.md",
     "Unreal Engine 5, 9 September 2025, 34.99 at release, now 17.99.",
     "Unreal Engine 5, 9 September 2025, 34.99 (at half price when read)."),
    ("10-similar-games.md",
     "copied in detail; 22.99 before, 9.99 now; 500,000",
     "copied in detail; 22.99; 500,000"),
    ("12-sources.md",
     "Five SteamSpy pages with wrongly guessed numbers",
     "Steam showed the store pages of other games with regional prices, so US prices are taken from SteamSpy. Five SteamSpy pages with wrongly guessed numbers"),
]
for f, old, new in JOBS:
    p = B + f
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    print(f, n, old[:40])
    if n == 1:
        open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
