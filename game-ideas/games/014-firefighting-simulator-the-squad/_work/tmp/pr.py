B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
JOBS = [
    ("images/index.md",
     "Pre-alpha picture from 2016 (published 2017):",
     "Pre-alpha picture (file name dated November 2016, published 2017):"),
    ("images/index.md",
     "a mate stands inside a house of corrugated metal and shoots a long flat jet out of the window against the fence, where it bursts into white spray",
     "a long flat jet shoots out of the window of a house of corrugated metal (the crew box says mate 1 is \"Starting quenching\"; he is not to be seen) and bursts into white spray on the fence"),
    ("images/index.md",
     "one last flame on its roof",
     "one flame still on its roof"),
    ("images/index.md",
     "a framed photo of a black cat, an old mobile phone, a dark book,",
     "a framed photo of a black cat, a cordless telephone, a dark book,"),
    ("images/index.md",
     "black-and-white portraits and dark flowered wallpaper in torch light",
     "black-and-white portraits and dark flowered wallpaper in a small pool of light"),
    ("images/index.md",
     "long wing with small fires, two dark smoke columns",
     "a long black wing, small fires on the ground along the shore, two dark smoke columns"),
    ("01-gameplay.md",
     "a round burst of spray where it hits a near wall (`089-kiosk-fire-spray-cloud-on-wall.jpg`, `090-quench-room-training-jet-and-spray.jpg`)",
     "a round burst of spray where it hits a wall or a fence (`089-kiosk-fire-spray-cloud-on-wall.jpg`, `090-quench-room-training-jet-and-spray.jpg`)"),
]
for f, old, new in JOBS:
    p = B + f
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    print(f, n, old[:40])
    if n == 1:
        open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
