def fix(p, a, b):
    s = open(p, encoding="utf-8").read()
    assert s.count(a) == 1, (p, a[:60], s.count(a))
    s = s.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
F = "02-content.md"
fix(F, "back to the start machine where guards wait (P391)", "back to the cuckoo clock where the game began, where guards wait (P391)")
fix(F, "met only as heads in the puzzle and as puppets (P663)", "met only as heads in the puzzle and as puppets; one player missed them altogether (P663)")
fix(F, "subtitles repeat or translate them when switched on (N156, N340).", "subtitles repeat or translate them when switched on (N156, N340; `020-screens-with-subtitle.jpg`).")
