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
G = "01-gameplay.md"
run([
(G, "Sally climbs over wrecks to Bachman School and sees Emily at a window.", "Sally climbs over wrecks to Bachman School and sees Emily at a window (`images/102-emily-at-the-lit-window.jpg`, probably this moment)."),
(G, "in front of it lies the first diary; a vent leads to the infirmary, where the first quartz frees the first stone person.", "in front of it lies the first diary (`images/100-diary-popup-first-day-before-eyes.jpg`); a vent leads to the infirmary, where the first quartz frees the first stone person (the freeing is shown in `images/111-quartz-frees-a-stone-inhabitant.jpg`)."),
(G, "put the film projectors out of action one after the other (`images/070-hiding-between-seats-from-exposure.jpg`).", "put the film projectors out of action one after the other (`images/070-hiding-between-seats-from-exposure.jpg`; Emily hangs like a puppet in `107-emily-strung-up-as-puppet.jpg`)."),
(G, "**Helplessness (mine).** A giant that cannot be fought.", "**Helplessness (mine).** A giant that cannot be fought (probably the pursuer in `images/127-chase-by-masked-giant-in-tunnel.jpg`)."),
])
