base = "D:/Omar Games/games/049-gylt/"
texts, bad = {}, 0
def get(f):
    if f not in texts: texts[f] = open(base + f, encoding="utf-8", newline="").read()
    return texts[f]
E = [
("08-what-players-liked.md", "Then 45 press reviews.", "Then 46 press reviews."),
("12-sources.md", "| https://www.esrb.org/ratings/39195/gylt/ | rating T: Fantasy Violence, Mild Blood; summary of what is shown (pages 39408 and 36627 at the same site show other games and were not used) |",
 "| https://www.esrb.org/ratings/39195/gylt/ and /36627/gylt/ | rating T: Fantasy Violence, Mild Blood (39195 for PC and Stadia, 36627 for Stadia); summary of what is shown (page 39408 at the same site shows another game and was not used) |"),
("12-sources.md", "| https://indiegamesdevel.com/gylt-our-review/ | general points |", "| https://indiegamesdevel.com/gylt-our-review/ | the barrier the cable car passes, battery cost of the silent attack, playing time, no difficulty choice |"),
("12-sources.md", "| https://gamerheadquarters.com/articles/gylt-review.html | general points |", "| https://gamerheadquarters.com/articles/gylt-review.html | drink machines as distraction, drawn scenes, endings tied to collecting, length |"),
("12-sources.md", "| https://generacionxbox.com/analisis-de-gylt/ | music and silence, ease, length |", "| https://generacionxbox.com/analisis-de-gylt/ | music and silence, ample batteries, the stealth attack alerts others, notebooks at the statues, length, endings |"),
("12-sources.md", "| 28 pictures, mostly story scenes and late places |", "| 29 pictures, mostly story scenes and late places |"),
("12-sources.md", "| press reviews, PCGamingWiki, store and publisher pages | the rest |", "| press reviews, PCGamingWiki, store and publisher pages | the other 46 |"),
("12-sources.md", "| psxbrasil.com.br/analise/gylt-review/ | the address shows an article about another game | that review |",
 "| psxbrasil.com.br/analise/gylt-review/ | the address shows an article about another game | that review |\n| xboxdynasty.de/review/gylt/ | only the data box and reader comments could be read (port by Parallel Circles, cloud save) | the text of that review |\n| codecmoments.com/game-review/gylt/ | the page needs JavaScript | one press review |\n| gaming.net/?p=239150 | the address shows the front page of the site, nothing about Gylt | nothing |"),
("12-sources.md", "Web searching stopped early because the shared search budget was used up.", "The first reader's web searching stopped when the shared search budget was used up; two more searches at the end, for the sixth picture and the actor, found nothing."),
("01-gameplay.md", "two more sources call it costly; GameSpew says it is free)", "two more sources call it costly; GameSpew says it is free; Generacion Xbox adds that it alerts monsters nearby)"),
("04-art-and-look.md", "at the end a giant looks down through the roof", "later a giant looks down through the roof"),
("05-story-and-characters.md", "that is not stated anywhere I read.", "that is not stated in any source read."),
("05-story-and-characters.md", "Sally pours the paper scraps into his hands (`121`); he understands that they are pieces of a second ticket.", "Sally pours the paper scraps into his hands (`121`; the line on screen there runs \"It comes from outside, but this world has changed it ... made it into something entirely new ...\", translated, apparently about the scraps); he understands that they are pieces of a second ticket."),
("05-story-and-characters.md", "\"Caged\", \"Here's the Truth\". No faces, no voices.", "\"Caged\", \"Here's the Truth\". A critic adds that a notebook and a ticket near each statue tell that person's story (Generacion Xbox, translated). No faces, no voices."),
("05-story-and-characters.md", "- Who the old man is, and why he may decide.", "- Who the old man is, and why he may decide.\n- How Emily crossed to the other side without a ticket (N44)."),
("09-what-players-disliked.md", "26 positive texts name a hard mode or difficulty choice.\n- **Reason:** without risk", "26 positive texts name a hard mode or difficulty choice. A critic, too, never had to hold an attack back (Generacion Xbox, translated).\n- **Reason:** without risk"),
("09-what-players-disliked.md", "- **How often:** see above; a frequent wish for an epilogue.", "- **How often:** see above; a frequent wish for an epilogue. A critic who saw two endings was left wanting more (Generacion Xbox, translated)."),
("09-what-players-disliked.md", "- **How often:** price or sale named in 109 / 10, short in 122 / 5.", "- **How often:** price or sale named in 109 / 10, short in 122 / 5. Generacion Xbox names the shortness first among the faults."),
("11-how-ours-could-be-better.md", "Drawings only where someone remembers something, in the drawing hand of that person.", "Drawings only where someone remembers something, in the drawing hand of that person (Gylt already paints its memory pictures; keep that, drop the drawn peaks)."),
("11-how-ours-could-be-better.md", "*A gentle ghost story for two on the sofa,", "*A gentle spooky story for two on the sofa,"),
("02-content.md", "A trick known to all guide writers: quit to the menu right after a kill, press Continue, and the kill counter is back at zero.\n", "A trick known to all guide writers: quit to the menu right after a kill, press Continue, and the kill counter is back at zero.\n\nOne global rate is public: Avoid the Violence has been earned by 11.8 % of players (Steam achievement page, 2026-12-25). The rates of the other 28 could not be read.\n"),
("images/index.md", "| Class with \"PATHETIC!\", \"GET LOST\", \"NO ONE IS GONNA MISS YOU\", \"GET A LIFE!!\" and \"SNOT!!\" on wall and board;", "| Class 105, the same corner as `029`, with \"PATHETIC!\", \"GET LOST\", \"NO ONE IS GONNA MISS YOU\" (the last word behind the desk), \"GET A LIFE!!\" and \"SNOT!!\" on wall and board;"),
("images/index.md", "the old man sits hunched on a bench behind her (by the staging, the ending where Sally leaves; guess).", "a hunched figure sits on a bench behind Emily (by the staging, the ending where Sally leaves; guess)."),
]
for f, old, new in E:
    t = get(f)
    crlf = "\r\n" in t
    o, n = (old.replace("\n", "\r\n"), new.replace("\n", "\r\n")) if crlf else (old, new)
    c = t.count(o)
    if c != 1:
        print("NOT APPLIED", f, repr(old[:90]), "found", c); bad += 1; continue
    texts[f] = t.replace(o, n)
for f, t in texts.items():
    open(base + f, "w", encoding="utf-8", newline="").write(t)
print("edits:", len(E) - bad, "applied,", bad, "failed")
