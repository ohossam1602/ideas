import io, sys

sys.stdout.reconfigure(encoding="utf-8")


def sub(path, old, new):
    with io.open(path, encoding="utf-8", newline="") as fh:
        t = fh.read()
    assert t.count(old) == 1, (path, old[:60], t.count(old))
    with io.open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(t.replace(old, new))
    print("ok", path, old[:40])


B = "D:/Omar Games/games/057-untitled-goose-game/"
P = B + "09-what-players-disliked.md"
with io.open(P, encoding="utf-8", newline="") as fh:
    t = fh.read()
a = t.index("**Reason:** a cause is stated for one trouble only:")
b = t.index("**For a new game:** test with old pads")
nl = "\r\n" if "\r\n" in t else "\n"
new = ("**Reason:** a cause is known for few of these. The hang in the menu came from Unity, the game's engine, failing to read the "
       "time-zone data of some Windows PCs (goose.game/history, 1.1.2). The bell is lost by carrying it into the garage and closing "
       "the door (N597). The patch notes also list fixes for places where the goose or a neighbour got stuck and for controller "
       "handling, without saying why they happened. For the rest we found no stated cause in the support page, the patch notes or "
       "the reviews; (guess) pads, Macs and streaming set-ups got less testing than the main systems, and goose or loose things can "
       "end up in places the physics does not let them out of.") + nl + nl
t = t[:a] + new + t[b:]
with io.open(P, "w", encoding="utf-8", newline="") as fh:
    fh.write(t)
print("ok 09-12")

S = B + "12-sources.md"
sub(S, "and .../audio/road-to-the-igf-... |",
       "and https://www.gamedeveloper.com/audio/road-to-the-igf-house-house-s-i-untitled-goose-game-i- |")
sub(S, "walkthrough-puzzle-guide/ and .../2/ |",
       "walkthrough-puzzle-guide/ and https://www.gamesradar.com/untitled-goose-game-walkthrough-puzzle-guide/2/ |")

C = "D:/Omar Games/checks/057-1.md"
sub(C, "6. 12: the five Polygon guides entered with full addresses (and the shortened GamesRadar and Screen Rant ones).",
       "6. 12: the five Polygon guides entered with full addresses; also expanded: the four GamesRadar UK pages, page 2 of the GamesRadar walkthrough, the Screen Rant walkthroughs, the second Game Developer page.")
sub(C, "It now reports no gaps. No US price lines were named.",
       "It now reports no gaps. US prices: none named by gm check; 19.99 and 7.99 (-60%) in 00, 03 and 09 compared with the US Steam page (2026-12-25): right, nothing changed.")
