base = "D:/Omar Games/games/049-gylt/"
def run(edits):
    texts, bad = {}, 0
    for f, old, new in edits:
        if f not in texts: texts[f] = open(base + f, encoding="utf-8", newline="").read()
        n = texts[f].count(old)
        if n != 1:
            print("NOT APPLIED", f, repr(old[:80]), "found", n); bad += 1; continue
        texts[f] = texts[f].replace(old, new)
    for f, t in texts.items():
        open(base + f, "w", encoding="utf-8", newline="").write(t)
    print("edits:", len(edits) - bad, "applied,", bad, "failed")
C = "07-controls-and-interface.md"
run([
(C, "| Subtitles | also gasps and shouts | bottom, typewriter letters |",
    "| Subtitles | also gasps and shouts | bottom, typewriter letters |\n| Diary card | a diary is found: title, one quoted line, the key that opens it | right side (`images/100-diary-popup-first-day-before-eyes.jpg`) |\n| Continue prompt (\"Weiter\" in German) | some story shots | top right (`images/103-torch-she-once-gave-emily.jpg`) |\n| Small round canary sign | seen on one screenshot; meaning not stated (guess: saving) | top right (`images/112-live-water-corridor-canary-sign.jpg`) |"),
(C, "- **Rucksack with four pages:** map, keys and important things, diaries, tools. Change page with the shoulder buttons.",
    "- **Rucksack with four pages:** map, keys and important things, diaries, tools. Change page with the shoulder buttons (L1/R1 on PlayStation, PgUp/PgDn on PC). The diary page is a grid of small icons: locked books, torn notebooks and a framed sign for each memory picture; the chosen painting or text opens at the left (`images/114-memory-picture-friends-playing.jpg`, `116-memory-picture-reading-at-night.jpg`)."),
(C, "visited rooms get a painted floor; unknown rooms are dark.", "visited rooms get a painted floor; unknown rooms are only white outlines on the dark."),
])
