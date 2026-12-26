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
run([
("05-story-and-characters.md", "They speak of miners who lost their minds in the mountain, of an unknown material on the far side of it, of \"rock people\" (P22, P460, N44; diary titles \"Working at the Mine\", \"The Rock People\", \"Depression Symptoms\", \"We Did This\").",
 "They speak of miners who lost their minds while digging there (P22, N44) and of a material found only in that mountain (P460). Diary titles point the same way: \"Working at the Mine\", \"The Rock People\", \"Depression Symptoms\", \"We Did This\" (Steam guide)."),
("07-controls-and-interface.md", "uses the word \"diegetic interface\" (P682)", "uses the word \"diegetic interface\" (translated from Spanish, P682)"),
])
