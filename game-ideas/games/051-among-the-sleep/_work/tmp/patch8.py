exec(open("D:/Omar Games/games/051-among-the-sleep/_work/tmp/patch1.py", encoding="utf-8").read().split('patch("07-controls')[0])
patch("09-what-players-disliked.md", [
 ("- **How often:** 19 of 901 (word search, each read). By date: 7 dated before that day (May 2014 to June 2015; several because the newer DK2 did not work), 7 in the seven weeks after it, 5 in 2016 and 2017. So the anger started at launch and went on for two years; about a third came right after the news. A review keeps the date of its first version: at least one early one was changed later.",
  "- **How often:** 19 of 901 (word search, each read). By date: 7 before 22 September 2015, 7 in the seven weeks after it, 5 in 2016 and 2017, so about a third came right after the news. Only four of the early ones surely came before it (February to June 2015: the newer DK2 did not work, the promise was still open). The other three (May 2014, January 2015) already speak of support dropped or removed; at least one of them was changed later, as a review keeps the date of its first version. The last is from May 2017."),
 ("- **Why it hurts:** the buyer cannot choose: the shop text speaks only of a child that wakes to mysterious sounds (Steam), and one who plays to forget his family's trouble meets it here (2014).",
  "- **Why it hurts:** the buyer cannot choose: the shop text calls it horror about a child woken by mysterious sounds and names neither drink nor violence at home (Steam), and one who plays to forget his family's trouble meets it here (2014)."),
])
patch("01-gameplay.md", [
 ("| 6 Torn | a grey plain, the playhouse, the house in the morning | follow the lamps; no puzzle | none |",
  "| 6 Torn | a grey plain, the playhouse, the house in the morning | follow the lamps; put the elephant into the machine and Teddy's arm into the slot | none |"),
])
patch("07-controls-and-interface.md", [
 ("and the controls screen of July 2019 lists a key for each action (picture 118).", "and the controls screen of July 2019 lists a key field for each action, movement included (picture 118)."),
])
patch("04-art-and-look.md", [
 ("and pure white means \"memory\".", "and pure white mostly means \"memory\"."),
 ("5. A glowing white shape means a memory or a way out (`027-memory-mother-kneeling.jpg`, `070-white-curtain-gate-on-pier.jpg`, `025-silver-curtain-in-cupboard.jpg`, `088-front-door-with-light.jpg`), so the player understands it without words. The other glowing white things are the monsters' eyes (`066-wild-haired-woman-attacks.jpg`, `091-museum-monster-models.jpg`).",
  "5. Glowing white mostly means a memory or a way out (`027-memory-mother-kneeling.jpg`, `070-white-curtain-gate-on-pier.jpg`, `025-silver-curtain-in-cupboard.jpg`, `088-front-door-with-light.jpg`), so the player understands it without words. It also marks the monsters' eyes (`066-wild-haired-woman-attacks.jpg`, `091-museum-monster-models.jpg`), the vanishing roots (`059-roots-burn-to-light.jpg`) and the moon key (`075-broken-bottle-moon-key.jpg`)."),
 ("| the player looks up at everything (`006-birthday-table-mother-with-cake.jpg`, `057-forest-manor-fireplace.jpg`) |", "| the player looks up at everything (`015-mother-opens-closet.jpg`, `057-forest-manor-fireplace.jpg`) |"),
 ("(walkthrough); later he rides on the child's back (`095-teddy-with-pink-elephant.jpg`, `013-carry-teddy-hint.jpg`).",
  "(walkthrough; `095-teddy-with-pink-elephant.jpg`); later he rides on the child's back (he asks for it in `013-carry-teddy-hint.jpg`; no still shows him riding)."),
 ("Floating: `074-throw-ball-at-bottle.jpg`, `031-machine-inventory-hint.jpg`;", "Floating: `074-throw-ball-at-bottle.jpg`, `078-throw-orange-at-lit-target.jpg`;"),
 ("`098-coat-and-boots-by-front-door.jpg`, `023-mothers-empty-bed.jpg`), copper a painted highlight",
  "`098-coat-and-boots-by-front-door.jpg`, `006-birthday-table-mother-with-cake.jpg`), copper a painted highlight"),
 ("A chair is five or six clear parts (`111-end-mother-crying-in-striped-light.jpg`),", "A stool is a seat, legs and two or three crossbars (`017-night-hallway-with-stool.jpg`),"),
])
patch("10-similar-games.md", [
 ("- **Not for ours:** paint and brush made from a dead body.", "- **Not for ours:** paint and brush made from a dead body. Clean replacement: paint from soot, rust, clay and leaves that the player gathers in the house."),
])
patch("08-what-players-liked.md", [
 ("- **How often:** about 180 of 998 (218 hold a word", "- **How often:** about 180 of 998 (an estimate: 218 hold a word"),
])
patch("06-sound-and-music.md", [
 ("About 180 of the 998 positive reviews praise it (218 hold a word", "About 180 of the 998 positive reviews praise it (an estimate: 218 hold a word"),
])

# the report
p = "D:/Omar Games/checks/051-1.md"
t = open(p, encoding="utf-8").read()
head, rep = t.split("## Repaired")
lines = rep.split("\n")
new = {
 "6.": "6. Done. Picture names added to the list and table lines of 04, sections 2-10 and 12, after looking at contact sheets; lines no still can show say so. Statements the pictures contradicted were corrected (drawers have two knobs; white marks eyes, vanishing roots and the moon key too; the pier has a veil, not a door).",
 "8.": "8. Done. 01 \"How a level is built\" rewritten as one row per chapter, after 02.",
 "9.": "9. Done, with one difference: 19 of 901 (word search, each read), 7 before the day, 7 in seven weeks after, 5 in 2016-17. The report's \"started at launch\" does not hold: only four complaints surely predate the news (February to June 2015); three dated May 2014 or January 2015 already speak of dropped or removed support (at least one was changed later). Also corrected in 03 and 11; \"wave\" in 09's update table toned down.",
}
done = set()
for i, l in enumerate(lines):
    for k, v in new.items():
        if l.startswith(k + " ") and k not in done:
            lines[i] = v
            done.add(k)
assert len(done) == 3, done
open(p, "w", encoding="utf-8", newline="\n").write(head + "## Repaired" + "\n".join(lines))
print("report updated")
