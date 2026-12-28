import re
def sub(f,prs):
    t=open(f,encoding="utf-8").read()
    for a,b in prs:
        if a not in t: print("MISSING",f,a[:60])
        t=t.replace(a,b)
    open(f,"w",encoding="utf-8").write(t)
sub("00-overview.md",[("Much of the subject (undressed search pictures, shooting at people, trafficking, drug smuggling) is **not for ours**","Some of the subject (undressed search pictures, the club and its cards, the love story, drug smuggling as a joke) is **not for ours**")])
sub("01-gameplay.md",[("| Shooting at runners with darts and bullets | Violence against people | Ring a bell, close a gate, call help in time |\n| Bomb on the desk, poison | Killing | A leaking parcel, a stuck machine to repair |\n",""),
("| Bribes as normal income | Teaches that it pays | Favours with a visible price; honest thanks |","| The guard's love story and the love letter | Romance | Brother and sister parted by the war; a letter from an old friend |\n\nShooting, bombs and dark humour are no problem as such; whether they fit a new game is a question of mood (see 11).")])
sub("02-content.md",[("Night club cards, pimp and victims, poison, shooting, drug smuggling as a running joke, the undressed picture.","Night club cards, pimp and victims, drug smuggling as a running joke, the undressed picture, the love story and the love letter.")])
sub("03-progression-and-economy.md",[("debt just ends the game. **Not for ours:** income from bribes, arrests and shooting.","debt just ends the game. Income from bribes and arrests we would leave out as well, because it bends the story (N200).")])
sub("04-art-and-look.md",[("| Crosshair on a person (`013`) | A lamp to follow someone who needs help |\n","| Heart-shaped locket (told, not seen) | A brother's old photograph |\n")])
sub("05-story-and-characters.md",[("Trafficking and the club (replace with a swindler and his victim), revenge murder (replace with a stolen thing to be brought back), poison and shooting for the order (replace with secret kindnesses: letting letters through), drugs (replace with jam or parrots), suicide attacks (replace with storms, power cuts, a runaway goat).","Trafficking and the club (replace with a swindler and his victim), the romance of Sergiu and Elisa and the love letter (replace with a brother and sister parted by the war), drugs taken as a joke (replace with jam or parrots). Attacks, poison and the revenge are allowed as dark matter, but heavy; a lighter game would take storms, power cuts and a stolen thing to be brought back.")])
sub("11-how-ours-could-be-better.md",[("| Shooting, bombs, poison | **Not for ours** |\n","| The love story and the love letter | **Not for ours**, romance; brother and sister work as well |\n| Shooting, bombs, poison | Allowed, but they break a warm mood and players find the shooting slow and clumsy (N931, N860) |\n"),
("| Bribes and arrest money as income | **Not for ours**; also bends the story (N200) |","| Bribes and arrest money as income | Bends the story: everybody gets arrested (N200) |"),
("He judges with the same rules","They judge with the same rules")])
for f in ("images/index.md","_work/keep.txt"):
    sub(f,[(" (Shooting at people: not for ours.)","")])
t=open("04-art-and-look.md",encoding="utf-8").read()
t=t.replace("## Text and signs","""## Camera, proportions, materials, light

- **Camera:** three fixed views at once: from above (yard), eye to eye (window), straight down (desk). They never move; the eye moves instead (`003`).
- **Proportions:** people outside are about as high as a stamp seal on the desk; the person at the window is as large as a passport page; the paper is the giant (`005`, `015`). Size shows what counts in this job.
- **Heads** have broad chins, deep eye rings and small mouths; shoulders disappear behind the counter (`003`, `015`).
- **Materials** are hinted at with a few blocks: scratches on the counter, studs on the metal, a ring binding, perforated paper edges (`002`, `003`).
- **Light:** one weak slanting beam falls across the dark wall behind the visitor (`005`, `010`); no shadows move.
- **Weather and time of day:** none seen in any picture; winter is only told. A chance left lying.
- **Level of detail:** highest on papers, lowest on people outside.

## Quality and age

It needs almost no power (P995: 84 MB, runs on "a literal potato") and looks the same as in 2013. Dated today: the picture area doesn't fill the screen, black borders all round (visible in every play picture), no larger letters, hard edges on high-resolution screens (N339, N324, N768). Timeless: the paper shapes and the few colours; one Russian player sees the style as the reason why it never got old (P562).

## Text and signs""")
open("04-art-and-look.md","w",encoding="utf-8").write(t)
