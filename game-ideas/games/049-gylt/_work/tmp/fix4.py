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
C = "02-content.md"
run([
(C, "`016-school-gate-with-caged-canaries.jpg`, `019-first-stranger-in-the-school-garden.jpg`.",
    "`016-school-gate-with-caged-canaries.jpg`, `019-first-stranger-in-the-school-garden.jpg`; Emily at a lit window: `102-emily-at-the-lit-window.jpg` (guess that it is this first sighting)."),
(C, "`036-running-through-locker-corridor.jpg`, `109-violence-bursts-in-with-fire.jpg`).",
    "`036-running-through-locker-corridor.jpg`, `037-fire-giant-behind-the-door-window.jpg`). More pictures: `100-diary-popup-first-day-before-eyes.jpg`, `101-insult-wall-i-should-be-used-to-it.jpg`, `106-room-with-coloured-lights.jpg`, `103-torch-she-once-gave-emily.jpg`, `112-live-water-corridor-canary-sign.jpg`."),
(C, "is seen early but cannot start. Pictures: `041-sneaking-behind-crates-in-store-shed.jpg`.",
    "is seen early but cannot start. Pictures: `041-sneaking-behind-crates-in-store-shed.jpg`; the memory found behind the doghouse: `115-memory-picture-goodbye.jpg`."),
(C, "`057-tv-wall-with-walking-doll.jpg`, `058-map-second-floor-nearly-complete.jpg`.",
    "`057-tv-wall-with-walking-doll.jpg`, `058-map-second-floor-nearly-complete.jpg`; the fire giant, probably from the laboratory fight (guess): `109-violence-bursts-in-with-fire.jpg`, `110-violence-from-below-in-smoke.jpg`."),
(C, "`064-theatre-foyer-with-lit-curtain-door.jpg`, `069-exposure-spider-with-searchlight-eye.jpg`.",
    "`064-theatre-foyer-with-lit-curtain-door.jpg`, `069-exposure-spider-with-searchlight-eye.jpg`, `107-emily-strung-up-as-puppet.jpg`, `108-see-through-monster-in-foyer.jpg`; the memory found upstairs: `117-memory-picture-at-the-new-house.jpg`."),
(C, "`073-arts-workshop-with-wooden-dolls.jpg`, `077-map-arts-center-first-floor.jpg`.",
    "`073-arts-workshop-with-wooden-dolls.jpg`, `077-map-arts-center-first-floor.jpg`; Sally with the new extinguisher: `104-sally-studies-fire-extinguisher.jpg` (guess that the room is here)."),
(C, "the reunion with Emily, the run from Helplessness, then the station and the choice. No picture of the endings or of Helplessness could be found.",
    "the reunion with Emily, the run from Helplessness, then the station and the choice. Pictures: `126-mine-run-emily-run.jpg`, `127-chase-by-masked-giant-in-tunnel.jpg` (probably Helplessness), `118-ink-ticket-choice-at-cable-car.jpg`, the three endings `128-ink-sally-in-cabin-emily-outside.jpg`, `119-ink-sally-left-among-monsters.jpg`, `120-ink-ending-poster-of-sally.jpg`, `121-ink-paper-scraps-to-old-man.jpg`, `122-ink-old-man-says-go.jpg`."),
(C, "A girl on her first day cannot say her name while everybody stares (GamingTrend)",
    "A girl on her first day cannot say her name while everybody stares (GamingTrend); the pop-up quotes it with \"I don't like it here\" (translated, `100`)"),
])
