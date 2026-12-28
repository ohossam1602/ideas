exec(open('/home/claude/gmwork/games/099-the-witness/_work/tmp/ed1.py').read().split('# ---------- 08')[0])
ed('11-how-ours-could-be-better.md',[('A late task joins two known rules in a new way; it never blurs the view.','A late task joins two known rules in a new way; it never blurs the view and never turns the controls round.'),
('A second round is a menu entry, never forced.','A second round is a menu entry, never forced. The game saves before it and says so.')])
ed('00-overview.md',[('It rests on Steam\'s own pages, 2,000 player reviews and 55 pictures.','It rests on Steam\'s own pages, 2,000 player reviews and 55 pictures. Of the reviews 1,069 were read to the last word, 931 long ones only in their first part (12, part 2).')])
p='/home/claude/gmwork/checks/099-1.md'
s=open(p).read().rstrip('\n')
assert '## Repaired' not in s
s+='''

## Repaired

Done on 2026-12-28. No web search and no page was needed; every row was tested against the whole review in raw.jsonl.

1. "Of 100" figures: both samples read to the last word (all 200) and sorted again; the lists with every review number are in `_work/notes.md`. Bad: repetition 39, no story 38, rules 31, pretentious 26, ending 21, slow 18, price 15, sick 13, sound or colour 10, disturbed panels 9, exact spot 9, phone game 8, challenge 4, lost 4, no music 4, waiting 3, redo 2. Good: beauty 43, learning 36, secrets 35, thoughts 27, one line 20, freedom 20, pride 14, calm 13, stays 12, together 4. Changed in 03, 04, 05, 06, 07, 08, 09. 08 and 09 put in the new order, and all references in 00, 08 and 11 moved with them (old and new numbers in the notes). N391 is not counted as sick (a figure of speech, reason in the notes). 09-12 got the line "Why" that was missing.
2. All merits now have their list of review numbers; the double P264 is gone.
3. 12 part 2 says plainly how the reviews were read, with new counts: 1,351 of 2,000 shortened in the portions (own count over the marks in them, not 1,267), 1,069 read whole after this repair, among them every review the manual cites, 931 only in their beginning. One sentence each in the basis of 08 and 09 and in 00. The ends of those 931 (about 814,000 characters) were not read, only searched.
4. Not changed in the matter: the manual was right. P964 tells not only of the image by Abbad but also of a Feynman recording below the marsh: the universe can be seen in wine, but it is there to make people glad. The three rows for it were left out; 00, 01 and 02 now name this recording. "Not for ours" stays.
5. 02 part 6 is a new table: 28 recordings with author, content, place and source, plus the talks of the team; 8 minutes; part 10 follows. 08-5 (old 08-7) gives the pairs as the reason.
6. 01 part 8: 14 or about 20 panels, way in, time to spare, restart, triangle practice, PS4 way round, mod, more numbers of tries (N346, N182).
7. Reversed controls, white grid and the spinning panel in 02 part 2.2 and 09-10, 11-12; 05 step 8 now rests on N266.
8. New part 2.0 in 02, "How the island lies" (picture 006 looked at again, own readings marked); boat and size in 01 part 6. The place of the bamboo jungle was not found. P151's west coast doesn't agree with P661 and picture 006 and is given as such.
9. New table "Single obstacles" in 01 part 4 with all named ones, good or bad marked as own judgement; also N643, who had to begin the whole game again.
10. 02 part 7: Buddha by the marsh apart from the praying woman; angel, girl, face of God, quarry and castle figures, sign on furniture, yin and yang added (23 finds).
11. 03 part 7: both rows put right, 2019 named as the weak year, with the small number of its reviews.
12. The save after the first ending told alike in 01, 03, 05 and 09, with N490 (last save deleted) as one more case; a row in the table of faults in 09.
13. 053 and 047 put right in 02, 04, `images/index.md` and `_work/keep.txt`; film of 10 minutes; P964 out of the sun line; offers N559, N1 and also Xbox Live Gold (P816); 370 and 430 panels.

Small things: all nine mended. Besides: 09-16 cited N82 for loneliness, who praises the silence (now N122); "most players" and estimates in 09-14, 09-17, 09-19 and 08-13 replaced by counts.
'''
open(p,'w').write(s+'\n')
