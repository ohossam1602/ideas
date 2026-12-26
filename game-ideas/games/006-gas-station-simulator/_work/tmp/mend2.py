import io
def sub(p,a,b,n=1):
    s=io.open(p,encoding='utf-8').read()
    if s.count(a)<1: print('MISSING',p,a[:60]); return
    io.open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b,n)); print('ok',p[:2],a[:40])
g='01-gameplay.md'; c='02-content.md'; pe='03-progression-and-economy.md'; ui='07-controls-and-interface.md'; d='09-what-players-disliked.md'
sub(pe,'In 2021 to 2022 only the player\'s own work counted for early gates (N952); staff work counts in later ones (Vulgar Knight tips).','Work by hired staff counts towards the fuelling, repair and checkout targets, but a target of 100 tips must be earned by the player (N952).')
sub(pe,'Later gates named by players: 150 cars, 250 checkouts, 50 or 70 car washes (car wash level).','Later gates named by players: 150 cars (N293), 250 checkouts (N677), 50 or 70 car washes for the car wash level (N670).')
sub(d,'in early challenges only the player\'s own work counted.','one target, collecting 100 tips, counts only the player\'s own work, not the staff\'s (N952).')
sub(pe,'custom price slider since May 2025 (example range','custom price slider since May 2025 (maximum $5, N888; example range')
sub(pe,'Popularity 8 to 10 and the car-wash targets (50 or 70 washes) are the usual grinds.','Popularity 8 to 10 (N482, P234, P247) and the car-wash targets (50 or 70 washes, N670) are the usual grinds.')
sub(pe,'- Homes are caravans; up to 3 workers at first, then 5 (2021), 6 (September 2022) and 8 (September 2023).','- Homes are caravans; up to 3 workers at first (N77, P93), then 5 (N79, November 2021), 6 (patch of September 2022) and 8 (Employee Update, September 2023).')
sub(pe,'reset and fire buttons (September 2023).','reset and fire buttons (Employee Update notes, September 2023).')
sub(g,'"Dispose of full bags and old furniture (2/12):','"Dispose of full bags and old furniture (2/12):') if False else None
sub(g,'**Dispose of full bags and old furniture (2/12):**','**Dispose of full bags and old furniture (2/12, task counter in picture 003):**')
sub(g,'the uncle gives goods and then demands $5,000 against a countdown of a few real minutes.','the uncle gives goods and then demands $5,000 against a countdown of five real minutes (P419).')
sub(g,'and changes how many cars come (Traffic Meter).','and changes how many cars come (Traffic Meter; developers, May 2025; tank size in picture 027).')
sub(g,'for example +$0.85). A radio sits on the counter.','for example +$0.85, picture 012). A radio sits on the counter.')
sub(g,'Under $150 there is a $25 delivery fee.','Under $150 there is a $25 delivery fee (economy update notes, January 2024).')
sub(g,'4. Each workshop level adds part types; level 5 handles two cars at once.','4. Higher workshop levels add repair types (Vulgar Knight tips); level 5 doubles the parts shelves (guide 2619309799).')
sub(g,'- **Toilet:** customers pay $1.50; it gets dirty.','- **Toilet:** customers pay $1.50 (picture 047; patch of September 2022); it gets dirty.')
sub(g,'(a 12-hour format became an option in November 2024)','(a 12-hour format became an option in November 2024, patch notes)')
sub(c,'the one you are not on pays the average of its last 7 days.','the one you are not on pays out from the average of its costs and revenues over its last seven days; each map needs seven days played first (developers, July 2024).')
sub(c,'PC > Management (December 2025).','PC > Management (developers, December 2025).')
sub(c,'| Each level adds a part type; level 5 takes two cars and doubles the parts shelves |','| Higher levels add repair types (Vulgar Knight tips); level 5 doubles the parts shelves (guide 2619309799) |')
sub(c,'Pays $1.50 per use; dirt there lowers cleanliness','Pays $1.50 per use (picture 047); dirt there lowers cleanliness')
sub(c,'toy car races ($20 at first), mini golf ($15), basketball court (about $1,000),','toy car races ($20 at first) and mini golf ($15, both from the achievement guide), basketball court (about $1,000, N136),')
sub(c,'Ferris wheel (about $15,000; you can ride it)','Ferris wheel (about $15,000, N472; you can ride it)')
sub(ui,'saved order lists (up to 3).','saved order lists, up to three per shop type (Valentine\'s Update, February 2023).')
