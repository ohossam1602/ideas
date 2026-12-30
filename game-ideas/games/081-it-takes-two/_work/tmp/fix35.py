import re
b='/home/user/gmwork/games/081-it-takes-two/'
def ed(f,pairs):
    s=open(b+f,encoding='utf-8').read()
    for a,c in pairs:
        assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,c)
    open(b+f,'w',encoding='utf-8').write(s)
ed('03-progression-and-economy.md',[
('("from a bumbling pup to a qualified race dog", P755 in short words of our own)','(P755 compares his partner with a clumsy puppy that became a race dog)'),
('"the second half is only fetching four pages" (N562, in short). "Overstays by a third" (N242, in short), "should be 6 to 7 hours" (N256, in short). Against that','the second half, which N562 calls a drawn-out fetching of four pages. N242 would cut a third, N256 would have liked six to seven hours. Against that'),
('302 had 12 hours or more, so many of them had seen the end.','302 had 12 hours or more, so many of them had probably seen the end.'),
])
ed('05-story-and-characters.md',[
('the toolbox locks them in. They blame','the toolbox stands in the way. They blame'),
('| P176, N126, N458-type view in P8 |','| P176, N126, P8 |'),
('the love returns "in five minutes" after ten hours (N429, in short)','N429 complains that ten hours of quarrel turn into love within five minutes'),
('"They abandon..." feelings aside, P985 sees what the scene shows perhaps without knowing it: Rose stops being a daughter and becomes a tool (translated, in short).','P985 sees what the scene shows, perhaps without knowing it: Rose stops being a daughter and becomes a tool (our short version of a long passage).'),
('- Bad language and sexual hints: "kids anymore (even beyond the cuss words...)" is how N103 warns; N613 counts sexual hints in the first 15 minutes; Hakim\'s hips (N759, P386).','- Swear words (N103 finds the game not for children because of them and of its themes), sexual hints in the first 15 minutes (N613), Hakim\'s thrusting hips (N759, P386).'),
('loud, with a Spanish-sounding accent, hip swings','loud, with an accent that players hear as Mexican (P16, P87; N675 calls him a stereotype), hip swings'),
('hides her fear, talks for both dolls','hides her fear'),
('friends for an hour, then enemies | the kangaroo-court humour, toilet paper |','allies for a time, then enemies | the duel on the plane, the love of toilet paper |'),
('| wants to be someone | boss, then forgiven; is told','| – | boss, then forgiven; is told'),
('She holds on to the edge with her hands','She holds on to the edge of the shelf'),
('"Love is work" (P59, translated from Chinese and there also in English)','"Love is Work" (P59)'),
('Length: "over 2 minutes" (N344, in short) to nearly five (N832).','Length: from more than two minutes (N344) to nearly five (N832).'),
('5. She holds','5. She holds') if False else ('**For ours:** a guilty moment','**For ours:** a guilty moment'),
])
