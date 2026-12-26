# Quote fixes: own words lose their quotation marks, real quotes get the exact wording.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

f = "00-overview.md"
r(f, "and the \"small unknown horror demo\" turns out", "and the small unknown horror demo turns out")
r(f, "from \"normal at night\" to \"something is in the bathroom\" to \"she is standing there\".", "from normal at night, to something in the bathroom, to her standing right there.")
f = "01-gameplay.md"
r(f, "A child's voice talks lightly about its father who killed them all \"and I will be coming back, and I'm bringing my new toys with me\".", "A child's voice talks lightly about its father who killed them all and ends: \"I will be coming back, and I'm bringing my new toys with me.\"")
r(f, "\"I have been here.\" The loop is understood without a word", "I have been here before: the loop is understood without a word")
r(f, "door, loop, \"go back\", R3, \"zoom at the gap\", \"walk towards her\", flashlight, mirror.", "door, loop, going back, R3, zooming at the gap, walking towards her, flashlight, mirror.")
r(f, "for example the steps of the clock (\"one stroke before midnight\")", "for example the strokes of the clock (stop one stroke before midnight)")
f = "02-content.md"
r(f, "replace it with \"clean the house with Lisa's memories\", a quiet mode in which each repaired object tells one good day of the family.", "replace it with a quiet mode in which the player tidies the house and each repaired object tells one good day of the family.")
f = "05-story-and-characters.md"
r(f, "promises to come back \"with my new toys\".", "promises: \"I will be coming back, and I'm bringing my new toys with me.\"")
r(f, "A blogger called the bag \"disturbing mixed with the totally WTF\".", "A blogger wrote that the talking bag \"mixes the disturbing with the totally WTF\".")
f = "07-controls-and-interface.md"
r(f, "| Fear level | \"full night\", \"with a night light\":", "| Fear level | full night, or with a night light:")
f = "09-what-players-disliked.md"
r(f, "\"I get the first giggle, then I say hello Lisa to the ghost but nothing happens\" (forum, 2014; shortened at the start)", "\"I can get the first giggle, then I say hello Lisa to the ghost but nothing happens\" (forum, 2014)")
f = "10-similar-games.md"
r(f, "Answers \"nothing left to do\" in `09-what-players-disliked.md`.", "Answers the missing second mode named in `09-what-players-disliked.md`.")
f = "11-how-ours-could-be-better.md"
r(f, "### 5. Tricks that say \"I was a trick\"", "### 5. Tricks that own up")
r(f, "The pause menu always has \"begin this round again\", \"go back one round\" and \"start again\".", "The pause menu always has three entries: begin this round again, go back one round, start again.")
r(f, "The question \"what happened here and who am I\" gets a plain answer", "What happened here, and who am I? Both get a plain answer")
r(f, "the list \"Why people stopped playing\" in 09 (nothing left after the end)", "the list of reasons to stop playing in 09 (nothing left after the end)")
r(f, "One quiet screen: \"Best alone, in the dark, with headphones. 35 minutes.\"", "One quiet screen: *Best alone, in the dark, with headphones. 35 minutes.*")
r(f, "frightens them in round 4: \"Who moved the chair?\"", "frightens them in round 4: *Who moved the chair?*")

files = {}
for f, old, new in E:
    if f not in files:
        files[f] = open(base + f, encoding="utf-8", newline="").read()
    t = files[f]
    n = t.count(old)
    if n != 1:
        print("MISSING" if n == 0 else "TWICE(%d)" % n, f, "::", old[:90])
        continue
    files[f] = t.replace(old, new)
for f, t in files.items():
    open(base + f, "w", encoding="utf-8", newline="").write(t)
print(len(E), "replacements planned,", len(files), "files written")
