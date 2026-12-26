import sys
sys.stdout.reconfigure(encoding="utf-8")
BASE="../"
E=[]
def rep(f,old,new): E.append((f,old,new))

rep("01-gameplay.md","**The powers are taken away once and given back.** The dream of chapter 13 begins at home on the sofa, and the hero brings neither blue nor red into it. He gets",
"**The dream takes both powers away and gives them back one by one.** Chapter 13 begins at home on the sofa, and the hero brings neither blue nor red into the dream. He gets")
rep("01-gameplay.md","(both held until the drones' mass is gone; this is before the purple power, and no source says what the two do together)",
"(both held until the drones' mass is gone, before he has the purple power; Wikipedia says the cannon harnesses the powers of the man and of the purple soldier, so this purple part is probably hers, guess)")
rep("02-content.md","He has no purple power yet, and no source says what both triggers do here (Gamer Journalist) |",
"He has no purple power yet (Gamer Journalist); Wikipedia says the cannon harnesses the powers of the man and of the purple soldier, so the part with both triggers is probably hers (guess) |")

F="06-sound-and-music.md"
rep(F,"noise for the aliens and for flight. Press Start hears",
"noise for the aliens and for flight. A player writing in Spanish hears much the same (P10, translated): piano in the few sad moments, muffled electronic noises in hunts and chases. Press Start hears")
rep(F,"The one moment where the sources name music is the drive home at the start (TheGamer, Finger Guns). Where the other pieces play: not found in the saved pages or the reviews, and the track titles alone do not show it.",
"The sources name music at two places: the drive home at the start (TheGamer, Finger Guns; a player calls \"the opening theme especially\" a masterpiece, P377) and a piano in the shelter of chapter 9 (Gamer Journalist, see under the table). Where the other pieces play: not found in the saved pages or in a search of the reviews, and the track titles alone do not show it.")

rep("09-what-players-disliked.md","At release the keyboard hardly worked: a hotfix of 17 November 2022 mended most keyboard faults,",
"At release many keyboards did nothing at all until the choice \"Keyboard & Mouse\" was found in the options under \"Game Controls\" (07, section 2); a hotfix of 17 November 2022 mended most keyboard faults,")

F="12-sources.md"
rep(F,"| https://gamerjournalist.com/what-do-the-endings-in-somerville-mean-answered/ |",
"| https://gamerjournalist.com/what-do-the-endings-in-somerville-mean-answered/ and ?p=132848 |")
rep(F,"| https://gamerjournalist.com/all-first-contact-ball-locations-in-somerville/ and ?p=132848 |",
"| https://gamerjournalist.com/all-first-contact-ball-locations-in-somerville/ |")
rep(F,"## 2. Shops, official pages, makers",
"Codes such as N166 or P260 in the manual are review numbers of our collection: N = negative, P = positive.\n\n## 2. Shops, official pages, makers")

texts={}; bad=[]
for f,o,n in E:
    if f not in texts: texts[f]=open(BASE+f,encoding="utf-8",newline="").read()
    c=texts[f].count(o)
    if c!=1: bad.append((f,c,o[:90]))
    else: texts[f]=texts[f].replace(o,n)
if bad:
    print("NOTHING SAVED"); [print(b) for b in bad]; sys.exit(1)
for f,t in texts.items(): open(BASE+f,"w",encoding="utf-8",newline="").write(t)
print("saved",len(E),"edits")

p="D:/Omar Games/checks/047-1.md"
t=open(p,encoding="utf-8",newline="").read()
for o,n in [
 ("06 music now names only the drive home as sourced, the meaning of piano and pulses marked as guess;",
  "06 music now names only the drive home and the chapter 9 shelter piano as sourced places, the meaning of piano and pulses marked as guess (a player, P10, hears much the same);"),
 ("the cannon's \"both\" in 01 and 02, saying that no source explains it;",
  "the cannon's \"both\" in 01 and 02, with Wikipedia's line that the cannon uses the purple soldier's powers too (that this is the purple part is marked guess);"),
 ("12 section 9 clash on the third power;",
  "12 section 9 clash on the third power, and in 12 the address ?p=132848 moved to its right row, review codes explained;")]:
    assert t.count(o)==1,(o)
    t=t.replace(o,n)
open(p,"w",encoding="utf-8",newline="").write(t)
print("report updated")
