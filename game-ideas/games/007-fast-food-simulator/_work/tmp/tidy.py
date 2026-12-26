BASE='D:/Omar Games/games/007-fast-food-simulator/'
E=[('01-gameplay.md','- Rubbish and spoiled food go into bins','- Rubbish and unwanted food go into bins'),
('09-what-players-disliked.md','players point to rivals that offer more, above all the free Supermarket Together. Not all of them are cheaper: Pizza House','players point to rivals that offer more, above all the free Supermarket Together. Paid rivals are not all cheaper: Pizza House'),
('09-what-players-disliked.md','(paid rivals in `10-similar-games.md`: 12.99 to 24.99 USD)','(most paid rivals on Steam ask 12.99 to 24.99 USD, see `10-similar-games.md`)')]
for f,o,n in E:
    b=open(BASE+f,'rb').read()
    assert b.count(o.encode())==1,(f,o)
    open(BASE+f,'wb').write(b.replace(o.encode(),n.encode()))
print('ok')
