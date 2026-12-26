def fix(p, a, b):
    s = open(p, encoding="utf-8").read()
    assert s.count(a) == 1, (p, a[:60], s.count(a))
    s = s.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
F = "05-story-and-characters.md"
fix(F, "Only a puzzle head and puppets (P663)", "Only a puzzle head and puppets; one player missed them altogether (P663)")
fix(F, "At the end of the chapter she is back at the telephone clock, where guards wait (P391)",
       "At the end of the chapter she is back at the giant cuckoo clock where the game began, and guards wait there (P391)")
fix(F, "| It is revenge: she ends the world that used her; \"destroyer of worlds\" | P1355, P773 |",
       "| It is revenge, or it turns her into the villain: she ends the world that used her (the last achievement is named \"Destroyer of worlds\") | P1355, P773 |")
