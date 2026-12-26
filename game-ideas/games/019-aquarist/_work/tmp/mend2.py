import io
p='D:/Omar Games/games/019-aquarist/07-controls-and-interface.md'
s=io.open(p,encoding='utf-8').read()
for old,new in [
 ('\n| Switch prompts seen | | | A grabs, X inspects, the direction pad sells (`008`) |',''),
 ('Picture proof: `006`, `040`, `047`, `083`, `085`.','On the Switch the prompts in `008` read: A grabs the object, X inspects, the direction pad sells it at the shown price; ZL and ZR change the slot.\n\nPicture proof: `006`, `008`, `040`, `047`, `083`, `085`.')]:
    assert s.count(old)==1,old
    s=s.replace(old,new)
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
p='D:/Omar Games/games/019-aquarist/10-similar-games.md'
s=io.open(p,encoding='utf-8').read()
for old,new in [
 ('**Better:** using a tool gives experience that makes the tool better (store page); furniture snaps into place (own knowledge, not from a page read for this manual). Part 2 has','**Better:** using a tool gives experience that makes the tool better (store page). Part 2 has'),
 ('**Better:** the store page promises "no time pressure or final score". Each job has a clear end; a percent number and a small sound tell when a part is clean (own knowledge, not from a page read for this manual). Friends can help.','**Better:** the store page promises "no time pressure or final score", soothing water sounds and the pleasure of washing "to a sparkling finish". Friends can help (online co-op).')]:
    assert s.count(old)==1,old
    s=s.replace(old,new)
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
