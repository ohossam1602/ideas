import pathlib
def rep(name, old, new):
    p = pathlib.Path(name)
    t = p.read_bytes().decode("utf-8")
    assert t.count(old) == 1, (name, old[:60], t.count(old))
    p.write_bytes(t.replace(old, new).encode("utf-8"))

f = "09-what-players-disliked.md"
rep(f, "| 10 | Rough edges in VR | 13 (4 %) |\r\n", "| 10 | Rough edges in VR | 13 (4 %) |\r\n\r\nPoints 11 to 18 below are smaller or counted differently, and are not in strict order of size.\r\n")
rep(f, "players who take the mouth for the way out can search for it for a long time (N254, P785).",
    "One player reports being stuck for half an hour until the way out turned out to be in that mouth (N254); another saw only black under water and found the mouth only with exposure and contrast at the maximum (P785).")
rep(f, "- **How often:** not counted. Only the 10 newest of the 284 written App Store reviews can be read without paying; one of them (1 December 2026) makes this complaint, and the site's own summary lists unclear controls among the complaints (Chrome-Stats).",
    "- **How often:** no share can be given. Of about 50 phone reviews shown on game-solver.com none complains about the controls and two praise them. Of the 284 written reviews Chrome-Stats shows only the 10 newest without payment: one of those (1 December 2026) makes this complaint, and the site's own summary lists unclear controls among the complaints.")
rep(f, "| Rewritten reviews |", "| February 2026 | \u2013 | N244: the Steam Deck ran at 60 pictures a second before and barely 35 now (translated). It names no update; the one of 19 December 2025 changed the light system (the link is a guess) |\r\n| Rewritten reviews |")
rep(f, "(P583, P639, P641)", "(P592, P639, P641)")

f = "02-content.md"
rep(f, "Several of these are the players' most common wishes (file 09, point 15).",
    "Some players ask for a few of these (about 15 reviews ask for a builder, random walks, a photo mode or a second player; file 09, point 15).")
rep(f, "a hidden Morse code message that none of them asks for (a comment under the studio's Chapter 0 post on itch.io; file 05)",
    "a hidden Morse code message that none of them asks for, probably in this chapter (guess from a comment under the studio's Chapter 0 post on itch.io; file 05)")

f = "05-story-and-characters.md"
rep(f, "There is no dialogue and nobody is named; the few words and voices are small or hidden (a \"lost sheep\" note in Chapter 0, a secret Morse code message, a whisper).",
    "There is no dialogue and nobody is named. Words and voices are rare and hidden (a secret Morse code message, a whisper); the notice about a lost sheep in Chapter 0 uses pictures only (picture 090).")
rep(f, "There is also a secret Morse code message: a player's comment under the studio's itch.io post on this chapter says it reads",
    "There is also a secret Morse code message, probably in this chapter (guess): a player's comment under the studio's itch.io post on Chapter 0 says it reads")
rep(f, "not found (saved pages, two web searches)", "not found (saved pages, the Steam guide 3468112928 to Chapter 0, two web searches)")
rep(f, "in Chapter 0 a \"lost sheep\" note with a sad face hangs on a board (pictures 090, 094)",
    "in Chapter 0 a notice without words on a board (magnifying glass, sheep, crying face) reports it missing, as we read it (pictures 090, 094)")
rep(f, "keep \"no words\", but plant the end early.", "keep words as rare as here, but plant the end early.")

f = "12-sources.md"
rep(f, "the drawings were looked at, not copied |\r\n",
    "the drawings were looked at, not copied |\r\n| https://steamcommunity.com/sharedfiles/filedetails/?id=3468112928 | guide to Chapter 0, searched for the hidden Morse code message: it does not mention it |\r\n")
