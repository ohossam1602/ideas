base='D:/Omar Games/games/029-zoo-simulator/'
def sub(f,old,new,count=1):
    s=open(base+f,encoding='utf-8',newline='').read()
    c=s.count(old)
    if c!=count: print('PROBLEM',f,c,old[:60]); return
    open(base+f,'w',encoding='utf-8',newline='').write(s.replace(old,new))
    print('ok',f,old[:40])
# 1 metacritic
sub('00-overview.md','Metacritic: no critic review and only one user score (8 of 10, September 2024), too few for an average; nothing found on OpenCritic',
    'Metacritic: no critic review; two user ratings (one positive, one mixed; the one text shown gives 8 of 10, September 2024), too few for a score; nothing found on OpenCritic')
sub('12-sources.md','no critic review; one user score (8 of 10, 6 September 2024)','no critic review; two user ratings, one text shown (8 of 10, 6 September 2024), no user score yet')
# 2 and 3 rivals
sub('10-similar-games.md','- **Worse:** only 68% of its players are content at the start, because of errors, escaping animals, many menus and half-explained systems (geekblog.net, October 2026). Critics liked it more (Metacritic 85 on PC at launch) than players.',
    '- **Worse:** 68% of its Steam reviews are positive (2026-12-25). A launch report (geekblog.net, October 2026, when Steam still said "Mostly Positive") names errors, escaping animals, many menus and half-explained systems. Critics liked it more (Metacritic 85 on PC at launch) than players.')
sub('10-similar-games.md','- **Better:** 60 basic animals with 10 looks each, crossing them into thousands of mixed animals, choices between kind and mean business. Goals never end.',
    '- **Better:** over 500 animals, each species in 10 looks, that can be crossed into more than 300,000 mixed ones; choices between kind and mean business.')
# 4 co-op
sub('10-similar-games.md','| A zoo together with friends | Zoo Life Simulator tries it |','| A zoo together with friends, at eye level | Zoo Tycoon offers four players; Zoo Life Simulator tries it in first person |')
sub('10-similar-games.md','| above and on foot | 63% of 1,622 |','| above and on foot, up to 4 together | 63% of 1,622 |')
sub('10-similar-games.md','| 2022 | first person | 97% of 38,714 |','| 2022 | first person, online co-op | 97% of 38,714 |')
sub('11-how-ours-could-be-better.md','of the eleven rivals in file 10, three already offer it, two of them with many reported faults.',
    'of the eleven rivals in file 10, four already offer shared play (Zoo Tycoon, Zoo Life Simulator, Animal Shelter 2, PowerWash Simulator), two of them with many reported faults.')
# 5 elephant
sub('02-content.md','| white rhino, elephant | 88.1% |','| white rhino | 88.1% |')
# achievements source of conditions
sub('02-content.md','so no share is known for them. The head of the page says "10 rare".',
    'so no share is known for them; their conditions come from the PlayStation trophy list (gamerguides.com). The head of the page says "10 rare".')
# 6 donation boxes
sub('03-progression-and-economy.md','| the best source, say several players |','| the best way to earn, says one Japanese player; two more find money easy with them |')
sub('03-progression-and-economy.md','**Two different games.** People who put donation boxes everywhere and walk the round say that money is easy. People who do not discover this wait. The game never says how strong the boxes are. So the pace depends on one hidden trick, not on good care for animals.',
    '**How much the boxes bring is disputed.** Three reviewers say that boxes make money easy or are the best way to it (two Japanese, one German); one who had placed every possible box still found himself waiting; the press test calls them a help against slow income. The game never says how strong they are. So the pace may hang on how many boxes are placed and emptied rather than on good care for the animals (guess).')
# 7 basis
sub('08-what-players-liked.md','133 of the positive and 52 of the negative ones have real text; the others are one word or a sign.',
    '133 of the positive and 52 of the negative ones have a text of their own; the others are a single word or a sign, and one negative review is only a Polish translation of another.')
sub('09-what-players-disliked.md','"Neg" = among the 52 negative reviews with text,','"Neg" = among the 52 negative reviews with a text of their own (see file 08),')
# index
sub('images/index.md','one big dark animal (guess: a hippo), seen head-on, tiny in the middle, boulders','one big dark animal, too far away to tell (rhino or hippo), tiny in the middle, boulders')
