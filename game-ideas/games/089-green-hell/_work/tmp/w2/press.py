A='''## The press

Thirteen reviews read by us on 29 December 2026 (as a small model gave them back, 12), in the order of their dates: Cultured Vultures 8/10 (5 September 2019), Capsule Computers 7/10 (10 September 2019), TechRaptor without a score (11 September 2019; Spirits part 1 on 7 February 2021, also without), Screen Rant 4/5 (26 September 2019), GameSpace 8.5/10 (1 October 2019), Nintendo Life 8/10 (Switch, 30 October 2020), The Sixth Axis 9/10 (11 March 2021), GameSkinny 8/10 (consoles, 8 June 2021), UploadVR "Recommended" (VR on Quest, 7 April 2022), God is a Geek 8.5/10 (11 April 2022), Corrosion Hour without a score (25 April 2023), Bonus Stage (no date; look 9, play 8, sound 7, second run 7). Four more only by their line at OpenCritic: COGconnected 85/100, The Games Machine 8/10, PlayStation Universe 7.5/10, Areajugones 7.5/10. Totals: Metacritic 78 from 13 reviews, none of them negative; OpenCritic 79, 58 % recommend.

| What papers praise | Who | Compare with players |
|---|---|---|
| **The place itself.** "a fantastic survival experience with an exemplary sense of place and peril." (The Sixth Axis); "perhaps one of the most well-realized and immersive environments in the genre." (GameSkinny); "the jungle itself is as beautiful as it is deadly." (God is a Geek) | nearly all | points 4 and 5 |
| **Hard, and rewarding for it.** "deliciously tough" (Screen Rant); "The game is unforgiving in a good way." (Capsule Computers); "It respects your time, doesn’t treat you like an idiot, and expects you to learn from your mistakes." (God is a Geek) | nearly all | point 1 |
| **A story in a kind of game that seldom has one.** "the best and most affecting narrative you will ever experience in a survival game." (Cultured Vultures); "The finale is fantastic, and worth buying this title for alone." (Bonus Stage) | Cultured Vultures, Bonus Stage, Screen Rant, TechRaptor, The Sixth Axis | point 3 |
| **Looking over the own body**, "one of Green Hell's greatest innovations" (Cultured Vultures); treating a snake bite is "a genuinely elating experience." (Nintendo Life) | Cultured Vultures, Nintendo Life | point 7 |
| **Sound.** "masterfully implemented." (Corrosion Hour); the jungle is "fully alive at all times." (Nintendo Life) | TechRaptor, Corrosion Hour, Nintendo Life, The Sixth Axis, Capsule Computers | point 8 |
| **The two voices** (06, "Voices") | Cultured Vultures, GameSpace | point 8; Bonus Stage disagrees |
| **The struggle for supplies instead of a ladder of machines:** other games "often turn into technology tree grinds." (Capsule Computers) | Capsule Computers | points 2 and 9 |
| **Levels one can set oneself.** "Thoroughly customisable experience and difficulty" | The Sixth Axis | point 19 |
| **Early access as it should be**, "an excellent example of how well Steam Early Access works for developers." | TechRaptor | point 13 |
| **The Switch version**: "the best example of its genre on Switch." | Nintendo Life | not on Steam |

**Where press and players differ.** Papers of 2019 put the story nearly as high as the difficulty; players name the difficulty first and by far. The four needs, the ninth point of the players, come up in few papers. Nobody in the press writes about playing together but Bonus Stage ("The multiplayer was brilliant."), since most tests are older than April 2020.
'''
B='''## The press

Same reviews, scores and dates as in 08.

| What papers blame | Who | Compare with players |
|---|---|---|
| **Saving only by hand.** "Losing an hour or two of progress because you forgot to save is absolutely infuriating." (Capsule Computers); save points "few and far between" (Screen Rant). The other side: "A constant autosave would certainly destroy some of the fear factor." (Cultured Vultures) | Capsule Computers, Screen Rant, GameSpace; The Sixth Axis finds it badly explained | point 9 |
| **A brutal start by trial and error.** "can be massively frustrating" (Screen Rant); "Extremely punishing at first." (The Sixth Axis); "Difficulty can be a bit steep even on normal" (GameSpace) | nearly all, mostly beside praise | points 4 and 11 |
| **Leeches as busywork.** "this quickly gets tiresome and like busywork." (Cultured Vultures) | Cultured Vultures, Bonus Stage | point 6 |
| **Needs that never rest.** "There were times when the constantly depleting health and stamina bars urged me to restart a save." (GameSkinny) | GameSkinny, Bonus Stage | point 5 |
| **Weak fighting:** most hunters fall to one arrow (TechRaptor); music that comes and goes in fights (Corrosion Hour) | TechRaptor, Corrosion Hour | points 17 and 19 |
| **Bag, crafting, handling.** "There is no need to have two crafting menus." (Bonus Stage); "filling bowls with water is a frustrating ordeal." (Capsule Computers); on Switch "a bit more of a chore than we'd have liked to see." (Nintendo Life) | Bonus Stage, Capsule Computers, TechRaptor, Nintendo Life | points 3, 13 and 17 |
| **Story: foreseen, cut short, or plain.** "comes too abruptly and breaks up the pattern of progression." (Cultured Vultures on the end); "While many of the twists are predictable" (Capsule Computers); "pretty standard fare for a survival story." (Corrosion Hour) | as named, GameSkinny | point 16 |
| **Hitches and seams.** "suffered some fairly regular frame hitches during my playthrough." (Cultured Vultures); on Switch "rough pixelation and plenty of low-res textures." (Nintendo Life) | Cultured Vultures, GameSpace, Corrosion Hour, Bonus Stage, Nintendo Life | point 15 |
| **Little aim in survival mode, a fixed map** | Bonus Stage, Corrosion Hour ("static.") | points 7 and 23 |
| **The hostile natives.** The game "could have performed just as well without hostile tribespeople." (Corrosion Hour); worry about old colonial tales (The Sixth Axis; 05) | Corrosion Hour, The Sixth Axis, Capsule Computers | point 18, where players blame their fighting, not their picture |
| **Shorter and tamer in VR** | UploadVR | not on Steam's page of this game |

**Where press and players differ.** The first two complaints of the players, bugs and broken co-op, hardly occur in the papers: most tested alone and in the first weeks. GameSpace even writes "Complaints are far and few between.", after it had to begin anew because of a fault with a bandage. *Too easy once set up* and *grind* need more hours than a test has (guess). No paper names motion sickness; whoever is struck by it probably does not finish the test (guess).
'''
for f,x in(('08-what-players-liked.md',A),('09-what-players-disliked.md',B)):
    t=open(f,encoding='utf-8').read(); m='## The press\n\nto be filled by the writer'
    assert t.count(m)==1; t=t.replace(m,x.rstrip()); open(f,'w',encoding='utf-8').write(t.rstrip()+'\n')
