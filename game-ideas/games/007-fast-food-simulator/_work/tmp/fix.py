import io, sys
BASE = 'D:/Omar Games/games/007-fast-food-simulator/'
E = []
def e(f, old, new): E.append((f, old, new))

# ---------- 10 similar games: US prices ----------
S = '10-similar-games.md'
e(S, r'''"Price" is the normal price in the same regional shop where Fast Food Simulator costs 7.99 (its US price is 14.99 USD). Fast Food Simulator itself: 86 % positive of about 10,220 reviews, one to six players.''',
     r'''"Price" is the normal price in US dollars in the US shop (pages read with `?cc=us`), without the winter sale of that day. Fast Food Simulator itself costs 14.99 (9.74 in the sale), is 86 % positive of about 10,220 reviews and takes one to six players.''')
e(S, r'''| Players | Price |''', r'''| Players | Price (USD) |''')
for old, new in [
    ('| 1 to 4, local and online | 10.49 |', '| 1 to 4, local and online | 19.99 |'),
    ('| 70 % of 1,733 (English) | local and online, versus | not noted |', '| 70 % of 1,733 (English) | local and online, versus | 39.99 |'),
    ('| 85 % of 8,656 (English) | 1 | 10.49 |', '| 85 % of 8,656 (English) | 1 | 19.99 |'),
    ('| online co-op | US 24.99 |', '| online co-op | 24.99 |'),
    ('| up to four friends | 9.99 |', '| up to four friends | 19.99 |'),
    ('| 79 % of 1,642 (English) | up to 4 | 8.29 |', '| 79 % of 1,642 (English) | up to 4 | 17.99 |'),
    ('| 87 % of 722 (English) | up to 6 | 4.99 |', '| 87 % of 722 (English) | up to 6 | 14.99 |'),
    ('| 88 % of 666 | up to 6 | 5.99 |', '| 88 % of 666 | up to 6 | 12.99 |'),
    ('| 85 % of 421 | 1 | not noted |', '| 85 % of 421 | 1 | 13.99 |'),
    ('| 93 % of 1,723 | 1 | 10.49 |', '| 93 % of 1,723 | 1 | 19.99 |'),
    ('| 1 | 0.99 USD |', '| 1 | 0.99 (App Store) |'),
    ('| 88 % of 1,718 | co-op | 10.45 |', '| 88 % of 1,718 | co-op | 19.90 |'),
    ('| 87 % of 66 | up to 8 | not noted |', '| 87 % of 66 | up to 8 | 14.99 |'),
]:
    e(S, old, new)
e(S, r'''the same idea with wraps for less than two thirds of the price, up to six players''',
     r'''the same idea with wraps at the same list price (14.99 USD), up to six players''')
e(S, r'''**Not for ours:** the rituals and spells of the successor; a harmless secret, such as who steals the pickles, does it too.''',
     r'''**Not for ours:** the rituals and spells of the successor (a harmless secret, such as who steals the pickles, does it too), and the pork sandwich on the menu (the store page's "Poppin' Pork"); sell chicken or fish instead.''')

# ---------- 09 dislikes ----------
S = '09-what-players-disliked.md'
e(S, r'''only three burgers, one building. Everything is seen after 5 to 15 hours.''',
     r'''only three burgers, one building. Everything is unlocked after 10 to 15 hours (7 to 12 for quick groups), and after level 30 nothing new comes.''')
e(S, r'''key art, cover and logo picture were made with AI. The developer says that nothing inside the game is, and gives money reasons (own post, 2025-01-28).''',
     r'''key art, cover and logo picture were made with AI. The store page discloses it: "The game does not contain AI-generated content. AI-generated content is used just for Steam Images." (Steam, 2026-12-25). The developer gave money reasons and promised, once the sales money had arrived, "we will renew all our AI art" and pay the artists well (own post, 2025-01-28). On 2026-12-25 this was still not done.''')
e(S, r'''further ones have 174 (a side remark in a long text), 135, 115 and 107.''',
     r'''further ones have 182 (a request for a real artist for the thumbnails), 174 (a side remark in a long text), 135, 115 and 107.''')
e(S, r'''players see it as contempt for artists and as false promise: the comic picture has nothing to do with the realistic game.''',
     r'''players see it as contempt for artists, as false advertising (the comic picture has nothing to do with the realistic game) and as a broken promise: new art was announced and has not come.''')
e(S, r'''No faster grill, no bigger fridge, no new room. Money piles up without use; after about level 30 nothing comes at all.''',
     r'''No faster grill, no bigger fridge, no new room. In some saves money piles up without use (in others the purse stays tight, see `03-progression-and-economy.md`); after about level 30 nothing comes at all.''')
e(S, r'''- **Reason:** free or cheaper rivals with more content exist (Supermarket Together is free; in the regional shop where this game costs 7.99, Wrap House Simulator costs 4.99; Steam, 2026-12-25).''',
     r'''- **Reason:** players point to rivals that offer more, above all the free Supermarket Together. Not all of them are cheaper: Pizza House Simulator costs 12.99 USD, Wrap House Simulator the same 14.99, PlateUp!, Cooking Simulator and Supermarket Simulator 19.99 (US list prices; Steam, 2026-12-25).''')
e(S, r'''- **For a new game:** many advise to buy it only in a sale. A low or free entry fits this genre better.''',
     r'''- **For a new game:** many advise to buy it only in a sale. The price itself is usual for the genre (paid rivals in `10-similar-games.md`: 12.99 to 24.99 USD); what players miss is content and growth. A free first stretch lets people judge that before paying (guess).''')
e(S, r'''everything cooked and everything left outside the fridge is gone in the morning, also when the fridge door stays open. The game doesn't warn.''',
     r'''cooked and fried food is gone in the morning wherever it lies. Cut vegetables and cheese, raw patties, frozen boxes, milk and opened sauce cans are lost when left outside the fridge or cold room, also when its door stays open. Bags of buns, stacked paper, cups, coffee beans, paper bags, oil, unopened cans and trays stay anywhere (`01-gameplay.md`). The game doesn't warn.''')
e(S, r'''only three or four orders fit; you must look up and scroll; nothing can be ticked off; no patience bar in the kitchen''',
     r'''only three or four orders fit; you must look up and scroll; there is no "done" mark (a card goes only when the guest has the food, and since 0.5.0 a click no longer collapses it, see `07-controls-and-interface.md`); no patience bar in the kitchen''')
e(S, r'''(from a real kitchen worker's view).''', r'''(from a real kitchen worker's view, January 2025).''')
e(S, r'''instead of new food, a cook and rush hours came an open world with motorcycles, seasons and colours.''',
     r'''players waited for new food, a cook and rush hours and saw an open world with motorcycles being built instead. The open world arrived with version 0.6.0 (November 2026); the cook followed only with 0.7.0 (December 2026), together with a snow map and Christmas decoration.''')
e(S, r'''"devs announced an open world nobody asked for and went radio silent". "Yall making an open world before the fast food portion of your fast-food game is even complete."''',
     r'''"devs announced an open world nobody asked for and went radio silent" (March 2026). "Yall making an open world before the fast food portion of your fast-food game is even complete." (January 2026).''')
e(S, r'''players report bans and deleted posts on Discord and in the forum after asking for news.''',
     r'''players report kicks, bans, deleted comments and threatened time-outs on Discord and in the forum after asking for news or criticising the silence.''')
e(S, r'''25 negative texts mention Discord, most of them for this reason. These are players' reports, not proven.''',
     r'''9 negative texts, by reading: 6 about Discord, 1 about the forum, 2 without naming the place. 25 negative texts mention Discord at all; most of the others say that the developers are silent there, the server is dead or the link broken, and one complains of a hostile community manager. These are players' reports, not proven.''')
e(S, r'''1. **Everything seen:** most stop after 5 to 15 hours; the average playing time is about 7 hours, the middle value 5 to 5.5 hours (SteamSpy and PlayTracker, 2026-12-25).''',
     r'''1. **Early, before everything is unlocked:** half of all owners stop within about five hours (middle value 5 h 12 min by SteamSpy, 5.5 h by PlayTracker; average about 7 h; 2026-12-25), while unlocking everything takes 7 to 12 hours for quick groups and 10 to 15 in general. Those who stay run out of new things (point 3).''')

# ---------- 03 progression and economy ----------
S = '03-progression-and-economy.md'
e(S, r'''Unlocks happen by themselves. There is no choice and no price except the first box.''',
     r'''Unlocks happen by themselves: the player chooses nothing and pays nothing for the unlock itself, but must then buy the new goods in the market, box by box.''')
e(S, r'''The first cart of one player cost 561 dollars (`063`).''',
     r'''A first cart costs 148 dollars (`097`); a cart with the most of every starting good costs 561 (`063`).''')
e(S, r'''The day of level 15 is the most expensive one: a full cart of oil, cups and fries costs 552 dollars (`073`).''',
     r'''When fries arrive at level 15, the new goods alone (oil, fry cups, frozen fries) can cost 552 dollars (`073`).''')
e(S, r'''Pictures of late saves show 2,000 to 6,500 dollars, one at level 80 shows 17,777 (`103`).''',
     r'''Pictures of saves from level 25 on show anything from 395 (level 26, `011`) to 6,547 dollars (level 33, `058`); one at level 80 shows 17,777 (`103`).''')
e(S, r'''**When money dies:** after the first week. One Spanish-speaking group never fell below 1,000 dollars again, and the game lost its sense for them (January 2026). The hidden cost of the game is not money but hands.''',
     r'''**When money dies:** in some saves only. One Spanish-speaking group never fell below 1,000 dollars again after the first week, and the game lost its sense for them (January 2026). Elsewhere the purse stays tight for long: 589, 388 and 918 dollars at levels 23 to 25 (TheGamer's pictures, above), 391 before a cart of 552 at level 15 (`073`), 395 at level 26 (`011`). The hidden cost of the game is more often hands than money.''')
e(S, r'''- The free Prologue (92 % positive, up to level 15) was the best advertisement: its players came over on the first day and wrote the kindest reviews.''',
     r'''- The free Prologue (92 % positive, up to level 15) brought early players: reviews of 10 to 12 December 2024 say that their writers had played it (Steam).''')

# ---------- 01 gameplay ----------
S = '01-gameplay.md'
e(S, r'''Four kinds in all (Steam guide).''',
     r'''A Steam coffee guide counts four kinds: regular, double, and most likely each of the two with milk (the last two are a guess: the part of the guide we read names only the first two).''')
e(S, r'''If the guest has already left, the receipt is void and the tray can't be marked.''',
     r'''If the guest has already left, the receipt is void and the tray can't be marked. "Ready" does not remove the order card from the monitors: it stays until the guest has the food (`07-controls-and-interface.md`).''')
e(S, r'''6. After eating he leaves money, tray and rubbish. Only who collects the money is paid. Rubbish into the bin, tray back under the till.''',
     r'''6. After eating he leaves money, tray and rubbish on the table. The money must be picked up, by a player or the busser: a meal whose money is left lying is not paid (Japanese review, December 2024). Rubbish into the bin, tray back under the till.''')
e(S, r'''Too slow means cancelled and food thrown away; there is no clear message for a new one (review, December 2026). All three order types can be switched off one by one (patch notes).''',
     r'''Too slow means cancelled and food thrown away; there is no clear message for a new one (review, December 2026). All three order types can be switched off one by one (patch notes).

- **What is carried:** the rider holds a package and a receipt (0.6.1 mended a receipt that stayed stuck in the hand after the ride). Burgers for online orders can be labelled since 0.6.2.
- **What it brings:** popularity, money and experience; since 0.6.2 all players see what the hired driver's runs earn (patch notes).
- **Not found:** how an order is taken on, how the address is shown or found, the time limit, and how much a delivery earns (looked in patch notes 0.6.0 to 0.7.0, the official site, the store page, the reviews since 21 November 2026 and a web search).

### Rubbish and bins (bags since 0.5.0, June 2025)
- Rubbish and spoiled food go into bins and can be taken to the dumpster (achievement "Clean Restaurant").
- Since 0.5.0 the bins use trash bags, sold in the market (patch notes; official site: "Trash Bag & Emptying Trash Bin"). They fill up, must be emptied and get a new bag (reviews, September 2025 and November 2026).
- The guests' waste station on the shop floor needs no bag and never has to be emptied (review, September 2025).
- One co-op pair could not put new bags in although they had them (review, October 2026).
- **Not found:** how much a bin holds, what a full one blocks, the price of the bags.''')
e(S, r'''| Worker | From | Does | Doesn't |
|---|---|---|---|
| Server | level 5 | carries trays marked "Ready" from the front counter | cook, take orders |
| Busser | level 5 | clears tables, brings the money | bring trays back under the till, so they run out |
| Restocker | since 0.3.0 | carries boxes from the lorry | sort: he uses any shelf |
| Cashier | since 0.4.0 | confirms orders, puts receipts on trays | fill cups, serve the drive-thru |
| Driver | since 0.6.0 | delivers online orders | |
| Cook, up to two | since 0.7.0 | grills beef, fries fries, nuggets and chicken; you tell him what and how much | build burgers |''',
     r'''| Worker | Hired from | In the game since | Does | Doesn't |
|---|---|---|---|---|
| Server | level 5 | launch | carries trays marked "Ready" from the front counter | cook, take orders |
| Busser | level 5 | launch | clears tables, brings the money | bring trays back under the till, so they run out |
| Restocker | level 5 | 0.3.0 | carries boxes from the lorry | sort: he uses any shelf |
| Cashier | level 5 | 0.4.0 | confirms orders, puts receipts on trays | fill cups, serve the drive-thru |
| Driver | not found | 0.6.0 | delivers online orders | |
| Cook, up to two | not found | 0.7.0 | grills beef, fries fries, nuggets and chicken; you tell him what and how much | build burgers |

Level 5 for the first four: GamerBlurb and a review of November 2026. For driver and cook no level was found (patch notes, official site, reviews, web search).''')
e(S, r'''| When to stop buying | hardly, there is always enough money after the first week |''',
     r'''| When to stop buying | partly: at first the purse is tight; later it depends on the save, and some groups never run low again (`03-progression-and-economy.md`) |''')

# ---------- 07 controls and interface ----------
S = '07-controls-and-interface.md'
e(S, r'''| Sprint | exists since launch (patch notes); the key was not found | |''',
     r'''| Sprint | exists since launch (patch notes); the key was not found | |
| Walking, jumping | the player walks and jumps (players jump into the lorry and wish to jump the counter); the keys were not found (guess: W, A, S, D and Space) | reviews |
| Kneeling or crouching | not found whether the game has it | |
| Voice | voice and text chat in co-op; the voice key was not found | store page |
| T, held | skip the opening tutorial | `098` |
| Controller | full support since 0.6.0; which button does what was not found | patch notes |''')
e(S, r'''**The hidden logic:**''',
     r'''No key list and no controller layout were found (looked in patch notes, official site, store page, PCGamingWiki, guides, the reviews and web searches).

**The hidden logic:**''')
e(S, r'''better reading from afar, an extra monitor at the fries.''',
     r'''better reading from afar, an extra monitor at the fries.
  - **When a card goes:** only when the guest has the food in hand. "Ready" on the tray does not remove it (review, May 2025, version 0.4), and there is no "done" mark.
  - **Hiding by hand:** until 0.5.0 a click on a card collapsed it, and players used that as their own "done" mark, screen by screen ("hide", "minimize"; reviews of January to May 2025). 0.5.0 (June 2025) treats it as a fault and lists as fixed "Orders getting collapsed while focusing the monitor"; a player regrets that a click no longer closes a card. No later way to hide a card was found.''')
e(S, r'''## Settings that players name''',
     r'''## Menus

- **Start:** a main menu with the game's logo (patch 0.6.0). The player picks a save (there are several, numbered; review and developer's post, December 2024), the difficulty and the day length. The start screen does not explain what the difficulty steps do (review, January 2025). No picture or full description of this menu or of the save screen was found.
- **Co-op:** the lobby list (`066`) has the buttons Refresh, Back, Create, Join Private Game and Join. Guests come in through friends, the public list or a password.
- **Escape menu:** pauses only when playing alone, since 0.3.0 (patch notes).
- **Character editor:** at the blue lockers, sliders and the buttons Apply and Leave (`030`, `031`).
- **Hiring:** computer, Management, Hiring; the burger maker already stands there as coming soon (official site). No picture of this screen was found.

## Tutorial

- **Step cards:** a dark card at the upper left names one step with two short hints, a yellow diamond marks the target in the world, and a yellow line says that holding T skips the tutorial (`098`, Portuguese interface). It begins with naming the restaurant, goes on to ordering and preparing food (Nerdy Bird Games) and takes five to ten minutes.
- **After it:** only the yellow notes with "?" and their films; there is no lesson for coffee (TheGamer).

## Saving

- **When:** automatically when a day ends. Walk to the car, hold the left button, read the day's page and click next; the game then says that it has saved (players' thread on Steam, December 2024; GamerBlurb, day-end guide).
- **Not in between:** one can save only before or after a whole shift (review, August 2026); leaving during the day loses that day (point 9 in `09-what-players-disliked.md`).
- **Save slots:** several, numbered. If they don't appear, the developer advises: turn off Steam Cloud for the game, delete the folder `ProjectBakery` under `AppData\Local`, make a new save, turn the cloud on again and choose the local save. This deletes the old saves (developer's post, 2024-12-12).
- **Not found:** a button to save by hand.

## Settings that players name''')
e(S, r'''| Three or four orders per monitor, no ticking off | orders are made twice (review, May 2025), a kitchen worker calls it "downright criminal" |''',
     r'''| Three or four orders per monitor, no "done" mark | orders are made twice (review, May 2025); a kitchen worker calls the missing "bump" "downright criminal" (January 2025) |''')

# ---------- 02 content ----------
S = '02-content.md'
e(S, r'''- The full list of clothes, letter styles and renovation parts.''',
     r'''- The full list of clothes, letter styles and renovation parts.
- The prices of the furniture sets and of the computer backgrounds (not found).''')

# ---------- 05 characters ----------
S = '05-story-and-characters.md'
e(S, r'''Hired on the computer; $2.50 an hour each''', r'''Hired on the computer (server, busser, cashier and restocker from level 5); $2.50 an hour each''')
e(S, r'''rides out with online orders; some players say he doesn't return |''',
     r'''rides out with online orders; one German review passes on community reports that he is not seen again after the first run |''')
e(S, r'''the long awaited hero; first reports say he sometimes drops things and burns patties |''',
     r'''the long awaited hero; the same review passes on reports of grill staff who drop the spatula and burn patties; no other source for either fault was found |''')

# ---------- 11 improvements: price advice ----------
S = '11-how-ours-could-be-better.md'
e(S, r'''then one single price clearly below 14.99 USD, no random boxes.''',
     r'''then one single price at the low end of what the closest rivals ask (12.99 to 14.99 USD in the US shop, 2026-12-25), no random boxes.''')

# ---------- images index ----------
S = 'images/index.md'
e(S, r'''The rule of the night in one picture: what was put in here is still there in the morning, everything else is gone.''',
     r'''The cold half of the night rule: cut food, raw patties and opened cans last only in here; bags of buns, cups and stacked paper stay anywhere, cooked food is lost anywhere.''')
e(S, r'''The reward of level 15 asks for more money than a careful player owns;''',
     r'''The reward of level 15 can ask for more money than the player owns;''')

# ---------- 12 sources ----------
S = '12-sources.md'
e(S, r'''| https://store.steampowered.com/app/2916430/Fast_Food_Simulator/ | facts, price, languages, computer needs, AI statement, Early Access answers, bundles |''',
     r'''| https://store.steampowered.com/app/2916430/Fast_Food_Simulator/ | facts, price, languages, computer needs, AI statement, Early Access answers, bundles, voice chat; read again with `?cc=us` for the US price |''')
e(S, r'''| https://store.steampowered.com/developer/noceilinggames | list of the developer's games |''',
     r'''| https://store.steampowered.com/developer/noceilinggames | list of the developer's games |
| https://steamcommunity.com/app/2916430/discussions/0/830448205345903527/ | developer's pinned post (December 2024): save slots that don't show, the save folder |
| https://steamcommunity.com/app/2916430/discussions/0/598513885981479548/ | players' thread (December 2024): the game saves when the day ends at the car |''')
e(S, r'''(address form https://store.steampowered.com/app/NUMBER/).''',
     r'''(address form https://store.steampowered.com/app/NUMBER/). All prices in `10-similar-games.md` were read again through the US shop (the same address with `?cc=us`, 2026-12-25). Web searches for key bindings, delivery orders and the level of cook and driver found nothing usable.''')

# ---------- apply ----------
files = {}
for f, old, new in E:
    if f not in files:
        raw = open(BASE + f, 'rb').read()
        bom = raw.startswith(b'\xef\xbb\xbf')
        t = raw.decode('utf-8-sig')
        files[f] = [t.replace('\r\n', '\n'), bom]
bad = 0
for f, old, new in E:
    c = files[f][0].count(old)
    if c != 1:
        bad += 1
        print('PROBLEM', f, 'count', c, ':', old[:90])
    else:
        files[f][0] = files[f][0].replace(old, new)
if bad:
    print('nothing written,', bad, 'problems')
    sys.exit(1)
for f, (t, bom) in files.items():
    data = t.replace('\n', '\r\n').encode('utf-8')
    open(BASE + f, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + data)
print('ok', len(E), 'edits in', len(files), 'files')
