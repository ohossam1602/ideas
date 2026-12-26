import io
p='D:/Omar Games/games/019-aquarist/11-how-ours-could-be-better.md'
s=io.open(p,encoding='utf-8').read()
for old,new in [
 ('None of the thirteen games in `10-similar-games.md` shows these on its store page, as far as we read.','None of the games in `10-similar-games.md` shows these on its store page, as far as we read.'),
 ('Aquarist has no phone version, so what we know comes from its Switch faults: tiny aim point, tiny letters, no touch (09-6).','Aquarist has no phone version, so what we know comes from its Switch faults: tiny aim point, tiny letters, no touch (09-6). What phone players already accept is in `10-similar-games.md`, games 14 to 16: free play with adverts, purchases and random boxes. We would copy the short steps, not the money side.')]:
    assert s.count(old)==1,old
    s=s.replace(old,new)
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
