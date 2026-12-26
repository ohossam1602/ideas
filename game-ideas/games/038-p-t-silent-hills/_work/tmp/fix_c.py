# Source and attribution fixes found on checking.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

r("07-controls-and-interface.md", "then the invented studio name with a strange sound (Den of Geek, 2019-08-20; `002-key-art-forest-stump.jpg`).", "then the invented studio logo with a spooky sound (BFI, 2024-08-12; `002-key-art-forest-stump.jpg`).")
r("01-gameplay.md", "**What being caught costs:** a short scene (length not found),", "**What being caught costs:** a scene of about 20 seconds (a fan soundtrack rip lists its sound as 0:21, silenthillmemories.net),")
r("02-content.md", "| Any | being caught |", "| Any | being caught (about 21 seconds, the length of its sound in a fan rip; silenthillmemories.net) |")
r("10-similar-games.md", "2. Being caught is part of the play: a short scene, then you go on where you were.", "2. Being caught is part of the play: about 20 seconds of film, then you go on where you were.")
r("06-sound-and-music.md", "The ending uses the old Silent Hill theme by **Akira Yamaoka** (same source).", "P.T. also includes the old Silent Hill theme by **Akira Yamaoka** (same source).")
r("06-sound-and-music.md", "| Ending | film | 2:28 | sad and warm, old series theme |", "| Ending | film | 2:28 | sad and warm |")

files = {}
for f, old, new in E:
    if f not in files:
        files[f] = open(base + f, encoding="utf-8", newline="").read()
    t = files[f]
    n = t.count(old)
    if n != 1:
        print("MISSING" if n == 0 else "TWICE(%d)" % n, f, "::", old[:90])
        continue
    files[f] = t.replace(old, new)
for f, t in files.items():
    open(base + f, "w", encoding="utf-8", newline="").write(t)
print(len(E), "replacements planned,", len(files), "files written")
