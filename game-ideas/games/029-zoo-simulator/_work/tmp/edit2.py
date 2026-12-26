base='D:/Omar Games/games/029-zoo-simulator/'
def sub(f,old,new,count=1):
    s=open(base+f,encoding='utf-8',newline='').read()
    c=s.count(old)
    if c!=count: print('PROBLEM',f,c,old[:60]); return
    open(base+f,'w',encoding='utf-8',newline='').write(s.replace(old,new))
    print('ok',f,c,old[:40])
sub('02-content.md','| below 16.8% |','| not listed |')
sub('02-content.md','| below |','| not listed |',13)
sub('02-content.md','The saved Steam page gives a percentage for 26; the other 14 stand below the last of them. Steam calls 10 of the 40 "rare", its word for under 10% of the players, so ten of these fourteen are under 10%.',
    'Steam\'s achievements page, read twice on 2026-12-25, gives a share for 26 and stops after the last one (16.8%). The other 14 are not listed there (guess: they are hidden achievements), so no share is known for them. The head of the page says "10 rare".')
sub('03-progression-and-economy.md','| End | cups and statues | 20 animals, 3 stars | below 16.8% |','| End | cups and statues | 20 animals, 3 stars | not listed on the Steam page |')
sub('12-sources.md','exact percentages of the 14 rarest achievements, time and difficulty on consoles','player shares of the 14 achievements that Steam\'s page does not list, time and difficulty on consoles')
