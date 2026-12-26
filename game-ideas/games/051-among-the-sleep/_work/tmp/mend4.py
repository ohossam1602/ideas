import io, sys, os, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
BASE = r"D:\Omar Games\games\051-among-the-sleep"

def section(text, start, end):
    a = text.index(start)
    b = text.index(end, a)
    return a, b

M = {}
M["03-progression-and-economy.md"] = [
 ("- **The same three hours are judged better the less they cost.** At 20 dollars 78 to 85 % were pleased, at 3 to 5 dollars 93 to 95 %. The game itself changed little in that time.",
  "- **The same three hours were judged better in later years.** In 2014, when the game cost 20 dollars, 85 % were pleased over the year (78 % in the first three days); from 2022 to 2026, the years of sales at 75 to 80 % off, 93 to 95 %. The game changed little, but these numbers cannot show that the price did it."),
 ("full controller support is promised, but the pad fails for some (about 18 reviews) |", "full controller support is named; about 18 of 901 negative reviews complain about pad and keys |"),
 ("6. Free additions and low prices went together with a rise from 78 % pleased (first weeks) to 93 % (2023 to 2026); how much each did cannot be told (section 7).",
  "6. Free additions and deep sales came in the same years as a rise from 85 % pleased (June 2014, the first full month) to 93 % (2023 to 2026); how much each did cannot be told (section 7)."),
]
M["09-what-players-disliked.md"] = [
 ("see 03: the same game rose from 78 to about 93 % positive once it was mostly bought on sale.",
  "see 03: 85 % positive in 2014, at full price, and 93 to 95 % in 2022 to 2026, years of deep sales; how much the price did cannot be told."),
]
M["11-how-ours-could-be-better.md"] = [
 ("The numbers behind it: at 20 dollars 78 % were pleased, at the later sale prices 93 to 95 % (file 03).",
  "The numbers behind it: in 2014, at 20 dollars, 85 % were pleased; in the years of deep sales (2022 to 2026) 93 to 95 % (file 03; the price is one likely cause, guess)."),
]
M["02-content.md"] = [
 ("| black plain, playhouse, house in the morning |", "| grey-brown plain, playhouse, house in the morning |"),
 ("Black plain with white scraps", "A grey-brown plain with white scraps"),
 ("| black plain |", "| grey-brown plain |"),
]
M["05-story-and-characters.md"] = [
 ("then the child alone with the book where the mother was (110)", "in another state the child alone with the book, bare branches where the mother was (110)"),
]
M["04-art-and-look.md"] = [
 ("| Painting becomes door | walking up to it | the woman in the picture walks off, the canvas melts into a passage. `054-lit-painting-as-gateway.jpg` |",
  "| Painting becomes door | walking up to it | the painting fades and the way goes on through it (`054-lit-painting-as-gateway.jpg`); in the painting of the well the woman walks off first (`053-painting-woman-at-well.jpg`) |"),
 ("| Playground later, the same yard | grey-green and teal fog, black leaves | orange flowers on long stalks work as lamps; one far lamp, cold blue light | `037-cave-with-orange-plants.jpg`, `042-playground-slide-in-fog.jpg`, `106-playground-by-night-spring-rider.jpg` |",
  "| Playground later, the same yard | grey-green and teal fog, black leaves | orange flowers on long stalks work as lamps; one far lamp, cold blue light | `042-playground-slide-in-fog.jpg`, `106-playground-by-night-spring-rider.jpg` |\n| Playground cave | black rock | orange glow plants against cold blue light from outside | `037-cave-with-orange-plants.jpg` |"),
 ("| Rain and lightning | first night | light bars wander over the ceiling, a second later thunder |", "| Rain and lightning | first night | flashes through the windows, then thunder |"),
]
M["10-similar-games.md"] = [
 ("- **Better:** honest about length and content, low price, calling as a play action.", "- **Better:** honest about length and content; calling as a play action."),
]

ok = True
for name, pairs in M.items():
    p = os.path.join(BASE, name)
    t = open(p, encoding="utf-8", newline="").read()
    for old, new in pairs:
        c = t.count(old)
        if c != 1:
            print("MISS", name, c, old[:80]); ok = False; continue
        t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="").write(t)
    print(name, "done")

# 04 section 7 Movement is replaced whole
p = os.path.join(BASE, "04-art-and-look.md")
t = open(p, encoding="utf-8", newline="").read()
a, b = section(t, "## 7. Movement", "## 8. Effects and weather")
new7 = """## 7. Movement

No video was seen for this manual. What follows is what writers report, plus what the stills show.

- **Child:** the makers simulated how small children waggle when they walk, how they crawl and climb, and let the child fall now and then when it runs (gamedeveloper.com, 2015-09-22). One player found the walk "just adorable", with "clenched fists waving around" (2016). In the pause menu the hands cover the eyes (`014-pause-menu-hands-over-eyes.jpg`).
- **Teddy:** in the first room he goes from thing to thing and the player follows him (walkthrough); later he rides on the child's back.
- **Mother:** stiff, above all in the cutscenes ("particularly stiff", Nerdly, 2019-05-31). In the last scene she sits with her head down or her hand before her face (111, 112).
- **Quality:** some players call the animation weak ("stiff and clunky", 2014; "poor", 2017); one calls the movement very smooth but slow (2016).
- **Monsters:** how they move could not be judged from stills; the tearing picture probably hides much of it (guess).

"""
t = t[:a] + new7 + t[b:]
open(p, "w", encoding="utf-8", newline="").write(t)
print("04 section 7 replaced")

# image index rows
p = os.path.join(BASE, "images", "index.md")
t = open(p, encoding="utf-8", newline="").read()
for old, new in [
  ("Cave at the start of the playground level: orange glowing plants", "Cave of the playground level: orange glowing plants"),
  ("a bright painting of a figure in white above a wooden wheel and a stream, under its own lamp", "a bright painting of a figure in white above a half-round, spoked wooden shape (mill wheel or arched bridge) over blue water, under its own lamp"),
]:
    c = t.count(old)
    if c != 1:
        print("MISS index", c, old[:80]); ok = False; continue
    t = t.replace(old, new)
open(p, "w", encoding="utf-8", newline="").write(t)

# 12: the chest line
p = os.path.join(BASE, "12-sources.md")
t = open(p, encoding="utf-8", newline="").read()
old = "(two reviews of 2020 say there is a present for collecting every drawing, one of them that it is only of use in a new run; neither names it, and a comment under the drawing guide asks the same)"
new = "(two reviews of 2020 say there is a present for collecting every drawing, one of them that it is only of use in a new run; a review of 2021 could not open the chest; none names it, and a comment under the drawing guide asks what it is)"
if t.count(old) != 1:
    print("MISS 12", t.count(old)); ok = False
t = t.replace(old, new)
open(p, "w", encoding="utf-8", newline="").write(t)
print("ALL OK" if ok else "SOME MISSED")
