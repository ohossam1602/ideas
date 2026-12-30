B='/home/user/gmwork/games/083-split-fiction/'
S={}
def r(f,a,b,n=1):
    if f not in S: S[f]=open(B+f,encoding='utf8').read()
    c=S[f].count(a)
    if c!=n: print('!!',f,c,a[:100]); return
    S[f]=S[f].replace(a,b)
f='02-content.md'
r(f,"Mio as a fish lifts a thing out of the water, Zoe holds it and shoots it off,","Mio as a fish holds a thing up, Zoe takes hold of it and shoots it off,")
r(f,'"data scene" (translated) at the end of the wall runs, which plays like','"data scene" (translated) that comes after the wall runs and plays like')
r(f,"for chapters 1 to 3 the second set was not found level by level, so a short level may still be missing there.","for chapter 3 the search showed only one page for the whole chapter in the second set, and chapters 1 and 2 were not searched there, so a short level may still be missing in these three.")
r(f,"**The steps** follow N558, the only review that tells them in order.","**The steps** follow N558, who tells them in order.")
r(f," | in the column before |"," | named at each point |",2)
f='01-gameplay.md'
r(f,"One or two levels and a boss or a side story of the other genre" if False else "one or two levels and a boss or a side story of the other genre","one or two levels and a boss or a side story from the other author")
r(f,"| Hit or shoot | depends on the chapter | aim help can be set (N214, P293) |","| Hit or shoot | depends on the chapter | aim help can be set (N214, P293). The weapons and tools also work against the partner: the two can hit and even kill each other (P497, N802°, P214, P278); since death costs nothing, this is a joke, not a loss |")
r(f,"the whole bar starts anew, whatever stage was reached; two players say so (N84°, N902), against P495°, who says of all bosses that a bitten bar never fills up again | N84°, N902, P495° |","both dead: the whole bar starts anew, whatever stage was reached. Two players say so (N84°, N902); P495° says of all bosses that a bitten bar never fills up again to 100 % | N84°, N902, P495° |")
r(f,"A few lost everything (N311°, N326).","One player lost everything after 14 hours (N326), one the same chapter twice (N311°), one was thrown back to the same place five times or more (N871°), two say they start over each time they come back (N409°, N982°).")
r(f,"can be started from a chapter list with fine steps (P30, P960, P659), so achievements need no second full run (P624°).","can be started from a chapter list with fine steps (P30, P960, P659), so achievements need no second full run (P624°). P235° found the steps too large: the running game saves often, the chapter list jumps only to bigger blocks.")
r(f,"| Family sharing? | the store lists it, and Remote Play Together as well; one player used family sharing until","| Family sharing? | the store lists it; one player used it until") if False else None
f='05-story-and-characters.md'
r(f,"| each now walks alone in the other's kind of world and calls for her |","| each walks alone in her own kind of world (Zoe in fantasy, Mio in science fiction: P504°, P647°) until they see each other again |")
r(f,"3. **","3. **",S[f].count("3. **") if f in S else 0) if False else None
r(f,"1. The machine is failing; Rader comes in and is beaten in a fight where the dividing line itself is the weapon.","1. The machine is failing; Rader comes in as a self-made god (\"See your maker!\", P68°) and is beaten in a fight where the dividing line itself is the weapon. One must beat him three times; he throws the bosses of all earlier stories at the two (N902; 02, section 5).")
r(f,"The first names are those of the director's daughters","Mio's father is Blake Hudson (019; track 34). The first names are those of the director's daughters")
f='07-controls-and-interface.md'
r(f,"a few lost all (N311°, N326); no hand save (N464°)","one lost all (N326), four more lost parts or start over each time (N311°, N871°, N409°, N982°); no hand save (N464°); on Steam the progress goes into the cloud (Steam news 2025-02-27)")
f='06-sound-and-music.md'
f='09-what-players-disliked.md'
r(f,"| 12 | Crashes, lines that break, lost progress | 61, 27, 6 | 6 |","| 12 | Crashes, lines that break, lost progress | 61, 27, 5 | 6 |")
r(f,"one was thrown back to the same place five times (N871°)","one was thrown back to the same place five times or more (N871°)")
r(f,"**How often:** 61 technique, 27 line, 6 progress; 50 positive reviews praise the smooth running.","**How often:** 61 technique, 27 line, 5 progress; 50 positive reviews praise the smooth running.\n\n**Bugs that stop the pair:** at the start of Rush Hour Zoe can't catch the hook, still not mended in September 2026 (N864); the motorbike scene hangs at times (N802°); a flower planted in the wrong colour in the Moon Market can't be changed back, and in the fight with Dark Mio one stays stuck in the enemy's view if the ball is destroyed (N884°, October 2026; loading the last save point helps).")
r(f,'Hardly anybody says so. One player is angry that a scene was changed later: "they censored the cursing arabic phone call" (N357; N221° tells of this scene).','One review of the 998 says so: "they censored the cursing arabic phone call" (N357, October 2025; N221° tells of the scene, in which somebody swears in Arabic). Our notes hold no maker\'s post about this change.')
r(f,"Rader takes up to half an hour.","Rader takes up to half an hour, must be beaten three times (N902, N545°, N314°), and if both die his whole bar is full again (N84°, N902).")
f='08-what-players-liked.md'
r(f,"Reviews in which the words stand (word search in ten languages over all 1,997 reviews; for Farmlife, Moon Market and the Monkey King the hits were read one by one, so these numbers are rough; praise and blame together):","Reviews that speak of the place, for better or worse (word search in more than ten languages over all 1,997 reviews; then every hit was read and only those kept that mean the place; good for \"about\", since a review that uses other words is missed):")
for a,b in [("| Farmlife with pigs and sausages | 42 | 32 |","| Farmlife with pigs and sausages | 42 | 31 |"),
 ("| Dragons | 49 | 26 |","| Dragons (the whole of chapter 5) | 47 | 23 |"),
 ('| Gameshow with the bomb, "Cold Potato" | 24 | 9 |','| Birthday Cake with the teeth | 17 | 16 |\n| Gameshow with the bomb, "Cold Potato" | 18 | 8 |'),
 ("| Moon Market with cats and potions | 18 | 10 |","| Moon Market with cats and potions | 15 | 10 |"),
 ("| Birthday Cake with the teeth | 15 | 12 |\n","| Telephone and robot test on the motorbike | 13 | 10 |\n| Monkey King's dance | 9 | 14 |\n"),
 ("| Pinball | 14 | 8 |","| Pinball | 13 | 8 |"),
 ("| Collapsing Star | 14 | 5 |","| Notebook with drawings | 13 | 7 |\n| Collapsing Star | 13 | 6 |"),
 ("| Telephone and robot test on the motorbike | 13 | 8 |\n",""),
 ("| Monkey King's dance | 12 | 14 |\n",""),
 ("| Notebook with drawings | 10 | 7 |\n","")]: r(f,a,b)
r(f,"is remembered as often as the whole dragon chapter.","is remembered as often as the whole dragon chapter (73 and 70 reviews). The Monkey King is the only one of the ten that more people of the bad side name than of the good side.")
f='12-sources.md'
r(f,"Twelve web searches were made on 30 December 2026.","Twelve web searches were made for the first version and six more for the first repair, all on 30 December 2026.")
r(f,"| names of levels and their chapter (not all: chapter 4 has more, see deltiasgaming.com) |","| names of levels and their chapter (not all: chapters 4, 6 and 8 have more, see deltiasgaming.com) |")
r(f,"for chapter 4 also The Dropship, Gun Upgrade, Soaring Desperados; page numbers 164487 Might of Dragons, 164680 Into the Storm, 164893 Megalith's Wrath) | names |","one page for each level of chapters 4 to 8. Beyond the names above: chapter 4 the-dropship, gun-upgrade, soaring-desperados, system-fail-safe-mode; chapter 5 a-serpentine-path; chapter 6 prison-ship, handy-drones, pinball-lock, maximum-security; chapter 8 a-new-perspective, face-to-face, outside-the-box, fight-a-god, final-showdown-rader-boss-fight; for chapter 7 no new name. Bosses: the-conductor, giant-crab-duck-demon. Page numbers 164487 Might of Dragons, 164680 Into the Storm, 164893 Megalith's Wrath, as seen by the checker. Also: all bench locations, all side story locations) | names; order of the end of chapter 5 |")
r(f,"middle for the order in chapters 4, 5 and 6","middle for the order in chapters 4, 5, 6 and 8")
r(f,"| Exact order of the levels in chapters 5 and 6; content of Freedom Fighters, Lord Evergreen, Craft Temple, Treasure Temple, Dragon Souls |","| Exact order of the levels in chapters 4, 5, 6 and 8; content of Freedom Fighters, Lord Evergreen, The Dropship, Gun Upgrade, Soaring Desperados, System Fail Safe Mode, Craft Temple, Treasure Temple, Dragon Souls, Prison Ship, Handy Drones, Face-to-Face |")
r(f,"(3) the walkthrough of chapters 5, 6 and 8,","(3) the walkthrough of chapters 4, 5, 6 and 8 (deltiasgaming.com has one page for each level, and one each for all benches and all doors of the side stories),")
r(f,"| 2025-02-13 | who are Mio and Zoe | 02, 05 |","| 2025-02-13 | who are Mio and Zoe; Zoe's sword on the dragon | 02, 05 |")
r(f,"| 2025-02-27 | PC needs, wide screens, helps, Steam Deck, no EA program | 03, 04, 07 |","| 2025-02-27 | PC needs, wide screens, helps, Steam Deck, progress in the cloud, no EA program | 01, 03, 04, 07 |")
f='images/index.md'
for f in ('images/index.md','_work/keep.txt'):
    r(f,"right Zoe's blue-grey armoured dragon crouches on a rock,","right Zoe's blue-grey armoured dragon crouches on a rock with its blue wings folded,")
    r(f,"before the gravestone of a loving father in evening sun.","before the gravestone of a loving father in evening sun; on the stone one can read \"Loving Father\", \"...AKE HUDSON\", \"April 1969 - Dec 2025\" and, faintly, \"only way to have a friend is to be one\".")
    r(f,"The last picture pays off both goals at once: the book and the father;","The last picture pays off both goals at once: the book and the father; the lesson of the story stands on the stone and nobody has to say it;")
    r(f,"A pale striped cat seen from above throws a long, much bigger dark shadow.","A pale striped cat with amber eyes and a small violet brooch, seen from above, throws a long, much bigger dark shadow; by eyes and brooch the same cat as in 023, so the Ice King.")
for k,v in S.items(): open(B+k,'w',encoding='utf8').write(v)
