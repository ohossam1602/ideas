exec(open('/home/claude/gmwork/games/099-the-witness/_work/tmp/ed1.py').read().split('# ---------- 08')[0])
ed('01-gameplay.md',[('but it may lie far back (P294, N614), and two players found none (N490, N970).','but it may lie far back (P294, N614), the last one may have been deleted (N490), and one player tells that all was gone (N970).')])
ed('03-progression-and-economy.md',[('For some it lay further back (P294, N614), and two found none after the ending (N490, N970).','For some it lay further back (P294, N614). N490 found the last save deleted and had to do several hard tasks again; for N970 all was gone.')])
ed('05-story-and-characters.md',[
('or none at all (N490, N970).','or the last one deleted, with several hard tasks to do again (N490), or none at all (N970).'),
('call it pretentious or the like.','call it pretentious or the like. Two feel that some texts look down on believers (N490, N97).'),
])
ed('09-what-players-disliked.md',[
('two report that their save was gone (N490, N970).','N490 found the last one deleted and had to do several hard tasks again; for N970 all was gone.'),
('| No older save left after the first ending | 2021 (N490), 2026 (N970) | not known; others found one (point 5) |','| Last save deleted (N490) or all of them gone (N970) after the first ending | 2021, 2026 | not known; others found one (point 5) |'),
])
ed('12-sources.md',[
('So today 1,065 reviews are read whole: 649 that were never shortened and 416 long ones. **Of 935 long reviews only the beginning was read**; their ends (about 820,000 characters)','So today 1,069 reviews are read whole: 649 that were never shortened and 420 long ones. **Of 931 long reviews only the beginning was read**; their ends (about 814,000 characters)'),
('and every shortened review that this manual cited at that time were read','and every shortened review that this manual cites were read'),
])
p=B+'_work/notes.md'; s=open(p).read()
i=s.index('- Reading of reviews: portions neg 01-09')
s=s[:i]+'''- Reading of reviews: the portions cut long reviews (1,351 of 2,000). Portions neg 01-09 and pos 01-07 were read by the first writer, who was stopped early; the second writer read pos 08-11 and tested 20 of the older notes. After the first repair 1,069 reviews are read whole (649 never cut, 420 long ones, among them both samples of 100 and every review the manual cites). 931 long ones are read only in their beginning (list: `_work/tmp/rest.txt`); their ends were searched for words only.
- "How often" numbers are one reader's sorting of 100 + 100 reviews, since 2026-12-28 on the whole text. The sample itself holds the most helpful reviews of each period, not a plain chance pick of all.
- The bamboo jungle's place on the island, the marks of five recordings' places and the titles of 21 recordings are not told in what was read.

## First repair, 2026-12-28 (from checks/099-1.md)
- 08 and 09 have a new order. Old number -> new number in 08: 5->6, 6->7, 7->5, 9->10, 10->9. In 09: 7->8, 8->7, 11->12, 12->14, 14->18, 15->17, 16->19, 17->15, 18->16, 19->11. All references in 00, 08 and 11 were moved with them. Older notes above still use the old numbers.
- Wine: the checker saw only the image by Abbad. P964 also tells of a Feynman recording below the marsh: one can see the universe in wine, but it is there to make people glad. So "praises wine" is right and stays, now with its place.
- No web search used, no page fetched. Small scripts: tmp/s2.py (samples whole), sort2.py (sorting), cov.py (what was read whole), ed1.py to ed6.py (changes), before/ (files as they were).
'''
open(p,'w').write(s)
