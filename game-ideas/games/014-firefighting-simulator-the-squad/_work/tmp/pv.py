B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
URL = "https://steamcommunity.com/sharedfiles/filedetails/?id=3460400606"
JOBS = [
    ("02-content.md",
     "a television station (N344).",
     "a television station (N344). A lit advertising panel at a burning kiosk in Downtown reads \"URBAN TOUCH\", \"FREE DRINKS\" and \"FREE ENTRY FROM 10 PM\" beside a disco ball (a player's screenshot, " + URL + "; picture not kept, it shows a player's name): *not for ours; paint bakery, bicycle or cinema signs.*"),
    ("11-how-ours-could-be-better.md",
     "| Trading cards, casino-like place, tight leather clothes | not for ours | Photos on the station wall; dance school; coats and work clothes |",
     "| Trading cards, casino-like place, night-club panel with free drinks, tight leather clothes | not for ours | Photos on the station wall; dance school; bakery and bicycle signs; coats and work clothes |"),
]
for f, old, new in JOBS:
    p = B + f
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    print(f, n, old[:40])
    if n == 1:
        open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
