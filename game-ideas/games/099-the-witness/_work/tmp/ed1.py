import re
B='/home/claude/gmwork/games/099-the-witness/'
def ed(f,rows):
    s=open(B+f,encoding='utf-8').read()
    for a,b in rows:
        if s.count(a)!=1: print('!!',f,s.count(a),a[:90]); continue
        s=s.replace(a,b)
    open(B+f,'w',encoding='utf-8',newline='\n').write(s)

# ---------- 08
ed('08-what-players-liked.md',[
('"How often" comes from 100 recommended reviews picked by chance, read, and sorted by hand: "35 of 100" means that 35 of these praise the point. It is one reader\'s judgement and may be off by about 10 either way. The word searches behind it are listed in 12. N and P with a number are the reviews.',
 '"How often" comes from 100 recommended reviews picked by chance, all read to their last word and sorted by hand: "36 of 100" means that 36 of these praise the point. The review numbers behind each figure stand in `_work/notes.md`. It is one reader\'s judgement and may be off by about 10 either way. Of the other long reviews many were read only in their first part (12, part 2). N and P with a number are the reviews.'),
('- **How often:** 40 of 100, the most named merit. It is also the usual kind word in bad reviews (N502, N537, N844).',
 '- **How often:** 43 of 100, the most named merit. 43 of the 100 bad reviews picked by chance praise the look too (such as N502, N218, N961).'),
('- **How often:** 35 of 100 (together with the click in the head).','- **How often:** 36 of 100 (together with the click in the head).'),
('- **How often:** 24 of 100 speak of secrets or of this second game.','- **How often:** 35 of 100 praise the secrets, hidden pictures or this second game.'),
('- **How often:** 19 of 100.','- **How often:** 20 of 100.'),
('- **How often:** 17 of 100.\n- **Why:** no wall ever','- **How often:** 20 of 100.\n- **Why:** no wall ever'),
('- **What:** texts, films and statues on seeing and knowing (P173, P964, P523).\n- **How often:** 17 of 100.\n- **Why:** some players find that the texts fit the place where they lie and the puzzle beside it (P173).',
 '- **What:** texts, films and statues on seeing and knowing; some call the whole game a work of art (P173, P964, P523, P896).\n- **How often:** 27 of 100.\n- **Why:** the texts fit the place where they lie and the puzzle beside it (P173, P523, P842): a saying about a veil in the temple where you look through screens, about beauty at the breaking waves, about the use of emptiness at the round pond. 02, part 6 lists the pairs.'),
('- **How often:** 13 of 100.\n- **Why:** no reward','- **How often:** 14 of 100.\n- **Why:** no reward'),
('- **How often:** 11 of 100.\n- **Why:** hours of looking','- **How often:** 12 of 100.\n- **Why:** hours of looking'),
('- **How often:** 10 of 100.\n- **Why:** you set the pace.','- **How often:** 13 of 100.\n- **Why:** you set the pace.'),
('- **How often:** counted with point 2; the word "respect" stands in few reviews.','- **How often:** counted with point 2, not sorted apart.'),
('- **How often:** 3 of 100.\n- **Why:** a second pair','- **How often:** 4 of 100 (P232, P295, P371, P845).\n- **Why:** a second pair'),
('- **How often:** estimate: about 2 of 100 (18 sentences with these words in 1,000 good reviews).','- **How often:** 1 of 100 in the sample (P232). A search for such words, each hit read, finds 17 of the 1,000 good reviews (P96, P196, P232, P280, P353, P365, P377, P384, P385, P483, P513, P566, P606, P714, P773, P782, P944).'),
('- **For ours:** small true thoughts, short, by choice.','- **For ours:** small true thoughts, short, by choice, and each one laid where the place itself shows what it says.'),
])
# ---------- 09
ed('09-what-players-disliked.md',[
('"37 of 100" means: of 100 bad reviews picked by chance and read, 37 make this complaint (one reader\'s sorting, about 10 either way). Several complaints can stand in one review. Word searches over all 2,000 are in 12. N and P with a number are the reviews.',
 '"39 of 100" means: of 100 bad reviews picked by chance and read to their last word, 39 make this complaint (one reader\'s sorting, about 10 either way; the review numbers stand in `_work/notes.md`). Several complaints can stand in one review. Of the other long reviews many were read only in their first part (12, part 2). Word searches over all 2,000 are in 12. N and P with a number are the reviews.'),
('- **How often:** 37 of 100.','- **How often:** 39 of 100.'),
('- **How often:** 31 of 100.','- **How often:** 38 of 100.'),
('- **How often:** 30 of 100.\n','- **How often:** 31 of 100.\n'),
('- **How often:** 23 of 100. The word search finds','- **How often:** 26 of 100. The word search finds'),
('An old save remains, but nobody says so (N579, P95).\n- **How often:** 19 of 100 name the ending.\n- **Why:** hours of work seem to be mocked (N18, P760).',
 'Nobody warns you (P959), and what is left differs: most who looked found an older save from just before (N579, N587, P95, P198); for others it lay further back, so that panels had to be solved again (N614, P294); two report that their save was gone (N490, N970). One lost all that was done since the program was started, because it saves on leaving (N921).\n- **How often:** 21 of 100 name the ending.\n- **Why:** hours of work seem to be mocked (N18, P760), and a real loss is possible on top (N490, N970).'),
('- **For ours:** the end must give: a party, a finished world, free play afterwards.','- **For ours:** the end must give: a party, a finished world, free play afterwards. Save by itself before every point of no return, and say so.'),
('- **What:** platforms with 30 seconds a trip, lifts, bridges, windmill, boat slower than walking; no quick travel; run key must be held (N622, N591, N740, N516, P650).\n- **How often:** 16 of 100.',
 '- **What:** platforms, lifts, bridges, windmill, boat slower than walking; no quick travel; run key must be held (N622, N591, N740, N516, P650). Times told: 7 seconds before a light beam starts and 12 for one short platform (N891), 30 for another (N547), 40 to 60 for some ways to open (N516).\n- **How often:** 18 of 100.'),
('- **How often:** 11 of 100; the words stand in 120 bad and also in 116 good reviews.','- **How often:** 13 of 100, and 7 of 100 good ones tell or warn of it too; the words stand in 120 bad and in 116 good reviews. It stands below the price by its count, but it weighs more: these people cannot play at all.'),
('- **What:** 40 dollars at the start is too much for line puzzles (N596, N547); the phone version costs 10 (N712).\n- **How often:** 10 of 100.','- **What:** 40 dollars at the start is too much for line puzzles (N596, N547), or it was not worth the money (N203, N430); the phone version costs 10 (N712).\n- **How often:** 15 of 100.'),
('- **How often:** 8 of 100.\n- **Why:** no second way','- **How often:** 10 of 100.\n- **Why:** no second way'),
('- **What:** panels that flicker, spin, scroll or are blotted; birds drowned by phones and drills (N12, N235, N214, P893).\n- **How often:** 7 of 100 for the panels.',
 '- **What:** panels that flicker, spin, scroll or are blotted; a bright white grid that flashes over nine tenths of one (N940); a spinning one that turns faster when the pointer goes left (P357); a mouse that works the wrong way round (N235, N266), so that the hand is disturbed as well as the eye; birds drowned by phones and drills (N12, P893).\n- **How often:** 9 of 100 for the panels.'),
('- **How often:** 54 bad and 35 good of 2,000 contain words for flashing or seizures.','- **How often:** 6 of the 9 in point 10 name the flashing (N84, N165, N390, N766, N974, N996). Over all, 54 bad and 35 good of 2,000 contain words for flashing or seizures.'),
('- **How often:** 4 of 100; more among those who wanted everything.\n- **Why:** it breaks the calm that they had come for.','- **How often:** 4 of 100; words for it stand in 57 bad and 69 good reviews, not all as a complaint.\n- **Why:** it breaks the calm that they had come for (N651, N832).'),
('- **How often:** 7 of 100.\n- **Why:** the task sits','- **How often:** 8 of 100.\n- **Why:** the task sits'),
('- **How often:** seldom in the sample, loud among people who want everything.','- **How often:** 3 of 100 (N648, N740, N871).'),
('- **How often:** estimate: 1 to 2 of 100.','- **How often:** none of the 100; told by the five named above and by N585, so a rare complaint.'),
('- **How often:** words for map and getting lost','- **How often:** 4 of 100 (N701, N811, N961, N991); words for map and getting lost'),
('- **What:** no music; empty and lonely after a while (N330, N617, N137, N82).\n- **How often:** 1 of 100 in the sample, 63 bad reviews with such words.','- **What:** no music; empty and lonely after a while (N330, N617, N137, N122).\n- **How often:** 4 of 100 (N44, N137, N701, N766); 63 bad reviews hold words for music.'),
('- **How often:** estimate: about 5 of 100.','- **How often:** 9 of 100.'),
('| Stuck on a platform or at a turning bridge in the marsh | 2023 to 2026 (N643, N757, N932, N966) | Steam news 2017-12-21 mended one such place; later reviews still tell of others |',
 '| Stuck on a platform or at a turning bridge in the marsh | 2023 to 2026 (N643, N757, N932, N966); N643 had to begin the whole game again, as it had been saved after the bridge moved | Steam news 2017-12-21 mended one such place; later reviews still tell of others |\n| No older save left after the first ending | 2021 (N490), 2026 (N970) | not known; others found one (point 5) |'),
])
