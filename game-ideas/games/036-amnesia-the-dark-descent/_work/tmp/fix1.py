import pathlib
def rep(f, old, new):
    p = pathlib.Path(f); s = p.read_text("utf-8")
    assert s.count(old) == 1, (f, old, s.count(old))
    p.write_text(s.replace(old, new), "utf-8", newline="\n")
F = "02-content.md"
rep(F, "first talk with Alexander heard; the Inner Sanctum is named | 2 / 1 / 0 |", "first talk with Alexander heard; the Inner Sanctum is named | 3 / 1 / 0 |")
rep(F, "climb out with planks, barrels or a box | 5 / 2 / 0 |", "climb out with planks, barrels or a box | 4 / 2 / 0 |")
rep(F, "first servant that really hunts; closets | 4 / 2 / 1 |", "first servant that really hunts; closets | 3 / 2 / 1 |")
rep(F, "many players stop here | about 20 / 1 / 1 |", "many players stop here | 19 / 1 / 1 |")
rep(F, "ritual memory where the player must pick up the dagger | 7 / 0 / 1 |", "ritual memory where the player must pick up the dagger | 6 / 0 / 1 |")
rep(F, "light and beauty beside torture | 4 / 1 / 0 |", "light and beauty beside torture | 5 / 1 / 0 |")
rep(F, "| captured | 1 / 0 / 0 |", "| captured | 0 / 0 / 0 |")
rep(F, "| three single men |", "| three single men |") if False else None
F = "01-gameplay.md"
rep(F, "| below 75 | louder crackle, beating heart, light swaying |\n",
       "| below 75 | louder crackle, beating heart, light swaying |\n| 65 and below | in certain places random events can start: insects crawl over the *screen*, footsteps behind the player come nearer, voices and whispering; the lower the sanity, the more often (editor wiki, code) |\n")
rep(F, "| very low | insects crawl over the *screen*, footsteps behind the player that come nearer, voices, whispering |\n", "")
rep(F, "with everything done so far, health 50 and sanity at least 40 (code).", "with everything done so far, health 50 and sanity at least 40 (code); the settings file also gives back at least a set amount of lamp oil (official wiki, value not published).")
rep(F, "| **Brute** | Sewer | metal in body and face, blade instead of a forearm, faster, can kill in one hit; heavy, scraping music | avoid, run early |",
       "| **Brute** | Sewer | faceless and \"metal-infested\", a huge blade for a left forearm, runs faster than Daniel, can kill in one hit (TV Tropes) | avoid, run early |")
rep(F, "three blind, chained men who hear; Alois, Basile, Malo", "three blinded, twisted men who hear: Alois, Basile, Malo")
rep(F, "The first servant that can kill comes after about a quarter of the game.", "No monster actually attacks until about a third of the way in (fan list on TV Tropes).")
rep(F, "Loved by nearly everybody.", "Bit-tech (2010) praised it and many players single it out (P872); a few disliked it (N16, N57, N94, N105).")
