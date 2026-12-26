BASE = 'D:/Omar Games/games/007-fast-food-simulator/'
def edit(path, pairs, crlf=True):
    raw = open(path, 'rb').read()
    bom = raw.startswith(b'\xef\xbb\xbf')
    t = raw.decode('utf-8-sig').replace('\r\n', '\n')
    for old, new in pairs:
        assert t.count(old) == 1, (path, old[:80], t.count(old))
        t = t.replace(old, new)
    if crlf:
        t = t.replace('\n', '\r\n')
    open(path, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + t.encode('utf-8'))

edit(BASE + '07-controls-and-interface.md', [(
r'''  - **When a card goes:** only when the guest has the food in hand.''', r'''  - **When a card goes:** when the guest has the food in hand.'''), (
r'''  - **Hiding by hand:** until 0.5.0 a click on a card collapsed it, and players used that as their own "done" mark, screen by screen ("hide", "minimize"; reviews of January to May 2025). 0.5.0 (June 2025) treats it as a fault and lists as fixed "Orders getting collapsed while focusing the monitor"; a player regrets that a click no longer closes a card. No later way to hide a card was found.''',
r'''  - **Hiding by hand:** up to version 0.4 a card could be hidden or minimised by hand, screen by screen, and players used that as their own "done" mark (reviews, January to May 2025; on the launch monitors each card has a small arrow beside the table number, `061`). 0.5.0 (June 2025) lists as fixed "Orders getting collapsed while focusing the monitor", and one player says that since then a click no longer closes a card. Whether a separate way to hide cards survived: not found.''')])

edit(BASE + '01-gameplay.md', [(
r'''"Ready" does not remove the order card from the monitors: it stays until the guest has the food''',
r'''"Ready" does not remove the order card from the monitors; it goes when the guest has the food'''), (
r'''- **What is carried:** the rider holds a package and a receipt (0.6.1 mended a receipt that stayed stuck in the hand after the ride).''',
r'''- **What is carried:** a package and its receipt (0.6.1 mended a receipt that stayed stuck in the player's hand after riding the motorcycle with a package).''')])

edit(BASE + '09-what-players-disliked.md', [(
r'''there is no "done" mark (a card goes only when the guest has the food, and since 0.5.0 a click no longer collapses it, see `07-controls-and-interface.md`)''',
r'''there is no "done" mark (a card goes when the guest has the food; hiding it by hand is reported only up to May 2025, see `07-controls-and-interface.md`)'''), (
r'''- **How often:** 60 negative texts, among them the two most voted of all (330 and 269 votes); further ones have 182 (a request for a real artist for the thumbnails), 174 (a side remark in a long text), 135, 115 and 107. The 60 is a word search (keyword hits, not read).''',
r'''- **How often:** 60 negative texts (word search: keyword hits, not read), among them the two most voted of all (330 and 269 votes); further ones have 174 (a side remark in a long text), 135, 115 and 107. A further text with 182 votes asks for a real artist without naming AI.'''), (
r'''so a crash or a leaver costs the whole day; some faults arrived with updates.''',
r'''so a crash, or quitting in the middle of your own day, throws the whole day away; some faults arrived with updates.'''), (
r'''- **Why:** in the long silence players kept asking; those who were banned say that criticism was removed instead of answered (their view, not proven).''',
r'''- **Why:** in the long silence players kept asking; those who were banned say that criticism was removed instead of answered (their view, not proven).
- **Quote:** "They banned me for speaking my mind." (June 2025).'''), (
r'''(in others the purse stays tight, see `03-progression-and-economy.md`)''',
r'''(in at least one long save the purse stays tight, see `03-progression-and-economy.md`)''')])

edit(BASE + '03-progression-and-economy.md', [(
r'''**When money dies:** in some saves only.''', r'''**When money dies:** not in every save.'''), (
r'''Elsewhere the purse stays tight for long: 589, 388 and 918 dollars at levels 23 to 25 (TheGamer's pictures, above), 391 before a cart of 552 at level 15 (`073`), 395 at level 26 (`011`).''',
r'''The save in TheGamer's pictures, though, still had only 589, 388 and 918 dollars at levels 23 to 25, and 391 before a cart of 552 at level 15 (`073`); one official picture shows 395 at level 26 (`011`).''')])

edit(BASE + '08-what-players-liked.md', [(
r'''It shows size, not an exact vote.''', r'''It shows size, not an exact vote: keyword hits, not read.''')])

edit('D:/Omar Games/checks/007-1.md', [(
r'''3. Mended, but not as proposed: hiding by hand was taken out in 0.5.0 (patch notes, "Orders getting collapsed while focusing the monitor" under Fixed; the review that closed cards by clicking says so after 0.5.0). 07, 01 and 09-16 give the history: no "done" mark, card gone when the guest has the food, no later way to hide one found.''',
r'''3. Mended: 07, 01 and 09-16 say there is no "done" mark and the card goes when the guest has the food. Not as proposed on hiding: it is reported only up to May 2025; 0.5.0 lists a collapse-on-focusing fix and one player says a click no longer closes a card; whether a hide function survived is "not found".'''), (
r'''7. Mended in 03, 01 and 09-5, with the tight purses seen in pictures.''',
r'''7. Mended in 03, 01 and 09-5; the counter-evidence is one save (TheGamer's pictures) and one official picture, and is said to be no more.'''), (
r'''how an order is taken on, how the address is found and the amount earned: "not found".''',
r'''how an order is taken on, how the address is found and the amount earned: "not found" (the Finnish and German delivery reviews add nothing on these).''')], crlf=False)
print('ok')
