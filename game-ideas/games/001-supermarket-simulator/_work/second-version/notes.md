# Notes on the work: blocked, skipped and still open

Game 001, Supermarket Simulator, 26 December 2026. The state is in `RESULT.md`; this page lists everything that didn't go as planned.

## Blocked

- **No live web pages.** The network settings of this computer refused every page that was tried: store.steampowered.com, pcgamingwiki.com, en.wikipedia.org, gamespew.com, opencritic.com and metacritic.com. No other way in was tried. Both checks and the repair therefore worked from the saved pages, news, reviews and pictures in `_work`, as START-HERE-NO-GITHUB.md allows.
- **Web search** was used twice, by the checker of round 2. It gave only addresses, and nothing in the manual rests on it.

## Couldn't be checked

| Point | Page that would be needed |
|---|---|
| Names of the first three achievements, day of each of the other twelve. The manual marks its dating as worked out | https://steamcommunity.com/stats/2670630/achievements/ |
| Whether the shop page has a notice about AI today | https://store.steampowered.com/app/2670630/?cc=us |
| How wrong change is taken back, and by which key | https://steamcommunity.com/app/2670630/discussions/ |
| Today's figures of the rivals and of SteamCharts (compared with the pages saved on 25 December only) | the addresses in `12-sources.md`, parts 2, 3 and 7 |
| Whether the picture addresses still lead to the pictures | the addresses in `images/index.md` |

## Done differently from the written order

- **Tools:** `setup_new_pc.py` runs on Windows only. The tools were copied outside the repository, their paths put right and the Windows file lock replaced by the Linux one. No changed tool is in this ZIP.
- **No "before" copy for round 2:** the repository holds none for game 001, so `gm changes` had nothing to compare. The checker of round 2 read all 13 files whole instead. A copy was made before the second repair and is in `tools/state/snap/001/`.
- **The 3 corrections after the last check** were put in by the lead and not checked by another helper. They are the checker's own rows. A sample of the reviews behind them was read again and fits.
- **`_work/handover.md`:** one folder path with a user name of an old PC was replaced by "(old scratch folder)". The version in the public repository still shows it.

## Still open, too small to stop the PASS

- `03`, section 8: one player's 40 hours for all achievements (N1045) fit the pace table as badly as the two faster ones named there. Not added.
- `09`, point 5: five more players (N719, N792, N906, N926, N991) report that the shop page shows no notice about AI. Not added.
- `gm quotes` still names 9 quotes that stand in no saved text. They are words on the game's screen, read from pictures.
- 19 of the 100 pictures are narrower than 1280 pixels.
- Not found, and said so in the manual: prices of several shop sections, of the vehicles, of corner and promotion shelves and of upright freezers; whether the fault reported in N1028 (Electronics pack) was repaired.

## For the owner

- `games/INDEX.md` still says "repaired, second check open" for game 001. The rules forbid changing that file here.
- Nothing was pushed to GitHub.
