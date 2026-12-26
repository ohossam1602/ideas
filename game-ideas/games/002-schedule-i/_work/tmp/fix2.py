# -*- coding: utf-8 -*-
p='D:/Omar Games/games/002-schedule-i/12-sources.md'
s=open(p,encoding='utf-8',newline='').read()
nl='\r\n' if '\r\n' in s else '\n'
def rep(old,new):
    global s
    o=old.replace('\n',nl); n=new.replace('\n',nl)
    assert s.count(o)==1,(s.count(o),old[:80]); s=s.replace(o,n)
rep('| https://vaporlens.app/app/3164500/schedule_i |','''| https://www.gamersheroes.com/game-guides/schedule-1-mixer-guide/ (read 2026-12-25) | the swap rules of every ingredient, from a Steam player's table (02, 8a) |
| https://schedule1.tools/how-it-works (read 2026-12-25) | order of one mixing step, price formula, base prices of all lines |
| https://schedule-1-calculator.com/blog/mastering-the-mixing-in-schedule-1 (read 2026-12-25) | the swap Smelly to Anti-Gravity |
| https://www.schedule1wiki.org/dealers (read 2026-12-25) | dealer homes and fees; no looks |
| https://gameranx.com/features/id/539192/article/schedule-1-how-to-access-warehouse-products-out-of-hours/ (read 2026-12-25) | picture of Oscar, the knock-out trick |
| https://www.bisecthosting.com/blog/schedule-1-drug-dealers-unlock-regions-how-to-get (read 2026-12-25) | dealers' homes, buy-ins, unlock ranks |
| https://gamesfuze.com/guides/how-to-unlock-all-dealers-and-suppliers-in-schedule-1/ (read 2026-12-25) | first dealer and supplier |
| https://vaporlens.app/app/3164500/schedule_i |''')
rep('| https://steamcommunity.com/app/3164500/guides/ and /discussions/1/599648005874822473/','''| https://www.pcgamesn.com/schedule-1/mix-recipes | robots.txt | a further recipe list |
| https://dotesports.com/indies/news/how-to-get-more-dealers-in-schedule-1 | refused | pictures of the dealers |
| https://www.ludo.guide/guide/schedule-i/items-equipment/consumables-utility-items, https://bo3.gg/games/articles/every-effect-and-how-to-obtain-it-in-schedule-1, https://schedule1-calculator.com/howitworks, https://schedule-i-mixer.pages.dev/help.html | opened, nothing used | no word on using your own goods; no swap list in the text |
| https://steamcommunity.com/app/3164500/guides/ and /discussions/1/599648005874822473/''')
rep('the exact delivery windows, and the points given for new mixes and wall drawings.','the exact delivery windows, the points given for new mixes and wall drawings, an official list of the swap rules of mixing (the one in 02, 8a is a community list), the button for using your own goods, the looks of the dealers Jane Lucero, Wei Long and Leo Rivers, what the warehouse figure Igor does, and the layout of the start and pause menus.')
rep('**Searches:** the shared search budget ran out during the night of 2026-12-25; later pages were found by links, and four searches were used for file 10.','**Searches:** the shared search budget ran out during the night of 2026-12-25; later pages were found by links, and four searches were used for file 10. The repair of the same day used six more (swap rules, using your own goods, dealers).')
open(p,'w',encoding='utf-8',newline='').write(s)
print('ok')
