import sys
def r(f,a,b):
    s=open(f,encoding='utf-8').read()
    if s.count(a)!=1: print("PROBLEM",f,s.count(a),a[:60]); return
    open(f,'w',encoding='utf-8').write(s.replace(a,b))
r('10-similar-games.md','| Fallout Shelter | cut-open shelter | 8 |','| Deadlight | looks: ruined houses from the side | 10 |\n| Fallout Shelter | cut-open shelter | 8 |')
r('10-similar-games.md','## The same house: board game and successors','''### 13. Deadlight
- **Better:** not found; N200 liked it a lot.
- **Worse:** it stuttered for P16, this one does not.
- **Worth learning:** many see a likeness only in the picture (P39, P196, P283); N56 even calls this game a clone of it. P196 names what makes the difference: the pencil effect. One strong drawing idea is enough to be told apart. In play the two have nothing in common, says P30.

## The same house: board game and successors''')
r('12-sources.md','| Sheltered | sheltered | 2 |','| Sheltered | sheltered | 2 |\n| Deadlight | deadlight | 10 |')
r('12-sources.md','2017-11-14, 2017-12-20','2017-11-14, 2017-11-22, 2017-12-20')
r('07-controls-and-interface.md','on laptops, Steam Deck, Switch and in Japanese | N129, N234,','on small or low-resolution screens, Steam Deck, Switch; also in Chinese and Japanese | N117, N129, N234,')
r('05-story-and-characters.md','the rebels take him away (N380).','the rebels take him away (N380); there he learns that his wife gave him false news to protect him (N173).')
r('02-content.md','| crowbar, shovel, knife, lockpick, weapons; level 2 hatchet | first purchase of most veterans |','| crowbar, shovel, knife, lockpick, weapons; level 2 hatchet | first purchase of most veterans; hatchet 5 weapon parts and 5 wood (P238) |')
r('00-overview.md','| Developer, publisher | 11 bit studios (Poland), both;','| Developer, publisher | 11 bit studios (Poland), both; known before for the Anomaly series (P196);')
