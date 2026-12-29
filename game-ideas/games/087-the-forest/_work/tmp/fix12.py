p='/home/claude/gmwork/games/087-the-forest/'
f=p+'_work/tmp/12-body.md'; s=open(f).read()
for a,b in [("| Who waits behind the changed boy | the last scene was altered in January 2018 (P276) |","| Last scene of the shooting ending | before 2018 the boy turned into a monster (P337, P207); altered in January 2018 (P276) |"),
("### Names of other games (figures in 10)\n","### Names of other games (figures in 10)\n\nTwo patterns also catch other things, which were taken out by reading: Stranded Deep 8 hits, 5 meant the game; Raft 11 hits, 5 meant the game, and one more review (P733) names it without a space before it.\n")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(f,'w').write(s)
f=p+'11-how-ours-could-be-better.md'; s=open(f).read()
a="## On phones"; assert s.count(a)==1
s=s.replace(a,"### 25. No half extras, no silent price\nA second way to play (goggles, console) is built from its own controls or not offered. A rise in price is told months ahead, with the reason, and set for each region with care. Answers 09-16 and 09-19.\n\n"+a)
open(f,'w').write(s)
