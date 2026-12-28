f='_work/notes.md';s=open(f,encoding='utf-8').read()
s=s.replace('- [ ] files 00-12','- [x] files 00-12 (all 13 written, read twice, checks run 2026-12-28)')
a='- Outside websites and new pictures refused by the network settings; work rests on saved Steam texts, 1,998 saved reviews and 69 candidate pictures.'
assert s.count(a)==1
s=s.replace(a,a+'''
- So missing: press reviews, team size, age rating, PCGamingWiki's list of keys and settings, official full lists of places, people, recipes and prices. The 2026 remake is known from search titles only (7 of 12 searches used).
- Steam hides all 59 achievements: no names, no use of the shares.
- No picture of the city map, night plan, options menu, trade table or a fight among the 69 candidates; 59 kept, 2 of them smaller than 1280.
- The marks for P20-P69 and P639-P824 were set twice, because later notes differed from the marks made while reading; the reading-time marks count (said in 12).
- Dislikes in 09 were renumbered by frequency on 2026-12-28; all references "09-x" in the other files were changed with them.
- `gm quotes`: 5 quotes "to look at" are 4 texts read from pictures 006, 007, 012 and one search title; all kept.
- Livia as the new person of the Final Cut is a guess (no pregnant housemate in any review before November 2019); the maker's text does not name her.
- The first tool step of this work read the shared memory twice before the ban in LOCAL.md had been read; nothing from it went into the manual.''')
open(f,'w',encoding='utf-8').write(s)
