import pathlib
def rep(f, old, new, n=1):
    p = pathlib.Path(f); s = p.read_text("utf-8")
    assert s.count(old) == n, (f, old[:40], s.count(old))
    p.write_text(s.replace(old, new), "utf-8", newline="\n")
F = "01-gameplay.md"
rep(F, "| above 75 | nothing, or a very quiet crackle in the dark |\n| below 75 | louder crackle, beating heart, light swaying |\n| 65 and below |",
"| while sanity is being lost | a dry crackle: quiet above 75, louder from 75 down to 51, loudest at 50 and below (code); a heart beats, louder and more often the lower the sanity |\n| 65 and below |")
rep(F, "| below 50 | view drags behind the mouse, walls and edges bend in waves, ghost trails, heavy breathing |\n",
"| low (the limits are settings whose values are not published) | view drags behind the mouse, walls and edges bend in waves, ghost trails, heavy breathing (code) |\n")
rep(F, "health 50 and sanity at least 40 (code); the settings file also gives back at least a set amount of lamp oil (official wiki, value not published).",
"health 50 and sanity at least 40 (code). Lamp oil is not topped up: the lines of code that would do this are switched off.")
rep(F, "| Lantern on | raises the sight range by half |",
"| Lantern on | the sight range is multiplied by 1.5 again at every look, and nothing shrinks it back (code; looks like a slip) |")
rep(F, "Hitting a monster with things costs it almost nothing (one fifth of the damage while awake, code). A few players killed one with many boxes; that was not planned (TV Tropes).",
"A thrown thing hurts a monster only if the blow is strong enough to count. A patrolling or idle one takes the full damage, one that has noticed or hunts the player takes a fifth (code). A few players killed one with many boxes; that was not planned (TV Tropes).")
rep(F, "turning x1.35, more damage (code)", "turning x1.35, double damage from blows (code)")
F = "03-progression-and-economy.md"
rep(F, "- After death the player keeps everything and gets back at least a set amount of health, sanity and oil.",
"- After death the player keeps everything, gets health back to 50 and sanity up to at least 40 (code); lamp oil is not topped up.")
