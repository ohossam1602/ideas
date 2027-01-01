import io
f='_work/notes.md'; t=io.open(f,encoding='utf-8').read()
a=t.index('## State'); b=t.index('## Problems and blockers')
t=t[:a]+'''## State
- Started 2027-01-01/02. Claim checked: claims/088.md names us. All sources in _work read whole; all 1,000 negative and 998 positive reviews read.
- Written: files 00 to 12, images/index.md (11 pictures). Last step: gm check, mending, report.

'''+t[b:]
t=t.replace("- Only 11 candidate pictures.","""- Only 11 candidate pictures, all from the store: no menu, map, building in progress, bunker, winter scene or companion near by.
- My rough tallies while reading were too high for some points; a hand count on a random sample was made before 08 and 09 (see "Honest counts").
- Another game's work folder (games/089-green-hell/_work/pages/) holds saved copies of two web pages about this game: w2-opencritic-sons.txt and w2-wikipedia-sons.txt. I did NOT open them, because the lead's note limits me to this game's _work and forbids copies of pages. If the lead allows it, they can fill the press gap in 00, 08, 09 and 12. The finished manual 089 (10-similar-games.md) names OpenCritic 78 and Metacritic 86 for this game; not checked here and not used.""",1)
t=t.replace("## WebSearch (2027-01-02, 9 searches of at most 12; titles only, no page opened)","## WebSearch (2027-01-02, 11 searches of at most 12; titles only, no page opened)")
t=t.replace("- Endings/keycards/recipes: guide titles only","- Searches 10 and 11: press marks (no mark in any title; gaming.net, gamereactor.eu, game8.co, xxlgamer.sk, legacy.prod.metacritic.com) and the full 1.0 change list (primagames.com, progameguides.com, comicbook.com, charlieintel.com: good places to fill the gap from another computer).\n- Endings/keycards/recipes: guide titles only",1)
io.open(f,'w',encoding='utf-8').write(t); print('notes ok')
