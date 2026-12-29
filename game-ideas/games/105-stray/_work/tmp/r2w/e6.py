exec(open('_work/tmp/r2w/ed.py').read())
f=F('02-content.md'); f.r("Zurks in three rooms and on the roof","Zurks on the way up and on the roof"); f.save()
f=F('08-what-players-liked.md')
f.r("One review can stand in several points. Every count","One review can stand in several points. A second reader coded a sample of 323 again: about 3 % of the codes were wrong and 1 to 2 % missing, so a share here and in 09 can be off by about three points in a hundred. Every count")
f.save()
f=F('_work/notes.md')
i=f.t.index('## Open points and blockers'); head,op=f.t[:i],f.t[i:]
def o(a,b):
    global op
    assert op.count(a)==1,a; op=op.replace(a,b)
o("| Keys on Switch; some keys on the keyboard (look closer, pages, camera) | Magic Game World, EIP Gaming, Nintendo Life |","| Keys on Switch; the pause key of the keyboard | Magic Game World, EIP Gaming, Gamenguides, Mejoress, Nintendo Life |")
o("contents of 4, 16, 18, 21, 22, 23; contents of 3, 6, 7, 8 only guessed","contents of 4, 16, 18, 21, 22, 23; contents of 3, 6, 7 only guessed (8: told by TallyMan Gaming, but not for which thing)")
o("| gamepressure, PowerPyx, TV Tropes, reviews |","| gamepressure (also its page on healing), PowerPyx, Gamer Guides, TV Tropes, reviews |")
o("| gamepressure, PowerPyx, Gamer Guides, reviews (P10: 1 to 2 hits) |","| gamepressure, PowerPyx, Gamer Guides (one hit; no times), reviews (P10: 1 to 2 hits) |")
o("| Real number of copies sold |","""| Sound: a Zurk alone and a warning before the swarm, the violet beam, a Sentinel at blue, yellow and red, eggs, the alarm; the loudness of music under a talk | A Sound Effect (read three times), Laced Records (two pages), TechRaptor, TallyMan Gaming 3 to 14 (a story, so only a hint), word search in all reviews. To be heard only in the game |
| Which piece plays in which scene | VGMdb gives all 70 titles; laid to the chapters by title and order, marked (g) in 06. "Roberto is Out" fits nowhere. Laced Records, Gamer Reverie, Sputnikmusic name no scenes |
| Look of chapters 3, 5, 7, 9, the factory and the metro | No picture; 04 rests on TallyMan Gaming, PowerPyx, TheGamer, Kotaku, and says so. Colours of Doc's house, the factory halls and the laboratory of chapter 3 are named nowhere |
| Chapters of pictures 012, 029, 049, 050, 053, 058 | Neither picture nor player's title says it |
| Real number of copies sold |""")
o("More pages were read than the 60 that were meant (about 110), because the memories were spread over many.","More pages were read than the 60 that were meant (about 150 with check 1 and its repair), because the memories were spread over many. Files `_work/pages/tallyman-*-look.txt` are second readings for look and sound.")
f.t=head+op; f.save()
f=F('_work/handover.md')
f.r("What stayed open stands in notes.md under `## Open points and blockers`.","Check 1 and its repair are done (29 December): new are the table of places in 04, the album by chapter and the table of events in 06, the table of dangers in 02; shares by hours, year and language stand only in the tables at the end of 08 and 09. What stayed open stands in notes.md under `## Open points and blockers`.")
f.save()
