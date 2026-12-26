base = 'D:/Omar Games/games/054-granny/'
def edit(fn, pairs):
    p = base + fn
    s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (fn, s.count(a), a)
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

table = '''None on Steam; about thirty positive reviews in our sample ask for them. The Android version got achievements with version 1.8.10 on 11 May 2026 (the maker's own note). A player's guide lists these sixteen, in the game's English words (Steam community guide, August 2026):

| Achievement | What it asks | Detail from the same guide |
|---|---|---|
| Quick door escape | "Escape through the door within a day (Not practice)." | any level |
| Extreme bloody escape | "Escape Granny's house on extreme and nightmare." | front door |
| Heat her up | "Lock Granny in the hot sauna" | sauna in the garage |
| Granny headshot | "Shoot Granny in the head with the shotgun" | |
| Burning eyes | "Spray pepper spray in Granny's eyes" | |
| Crush Granny | "Hit Granny with the car" | wait until she stands before or behind the running car |
| Frozen Granny | "Shatter the frozen Granny into a thousand pieces" | the freeze trap turns green when laid down |
| Chopped Granny | "Use the guillotine on Granny's lifeless body" | knock her out and drag her under the blade; she comes back |
| Shoot the big one | "Shoot the big spider with a shotgun" | the spider mother |
| Spider trapped | "Lock the spider in the attic" | the red button |
| Scare a rat | "Shoot a rat with a tranquilizer dart" | rats appear in the Halloween and Nightmare themes |
| Exploding gasoline | "Shoot the gasoline can with the shotgun" | |
| Sleepy teddy | "Put teddy in the crib in the attic" | crib behind the planks |
| The puzzle | "Complete the puzzle" | four pieces of a torn photo, assembled in the basement, give a sixth day |
| A Christmas slap | "Let Little Santa slap you" | Christmas theme: open the present near the front door |
| The Ghost | "Release the Ghost from the Cauldron" | Halloween theme: throw the dead rat into the cauldron in the yard; the ghost only adds mood |

For a designer: most of them reward playing with the things of the house, not surviving longer. No coins, no skins, no shop items in the original.'''
edit('02-content.md', [
 ('None on Steam; about thirty positive reviews in our sample ask for them. The Android version got achievements with version 1.8.10 on 11 May 2026 (the maker\'s own note). No coins, no skins, no shop items in the original.', table),
 ('| Picture pieces | complete the picture in the basement for a bonus day | places and number not found |',
  '| Picture pieces (4) | complete the torn photo in the basement for a bonus day | places not found |'),
 ('| "Little Santa" | Christmas theme only, living room with a tree, `108` | walks about; nothing more found | not reported |',
  '| "Little Santa" | Christmas theme only, out of a present near the front door, `108` | looks for you now and then and slaps you, so that you drop your item (player guide, August 2026) | no |\n| The cauldron ghost | Halloween theme only, yard | comes out when the dead rat is thrown into the cauldron; only mood (same guide) | no |'),
 ('| Ghost rats | Nightmare only, `106` | bite, call Granny | no |', '| Ghost rats | Nightmare theme, `106`; a 2026 guide says Halloween too | bite, call Granny | no |'),
 ('the exact chest puzzle, the number of picture pieces and the full list of death scenes.', 'the exact chest puzzle, the places of the picture pieces and the full list of death scenes.'),
])
edit('01-gameplay.md', [
 ('| Bonus day | On Practice, Easy and Normal a torn picture can be put together for one more day.', '| Bonus day | On Practice, Easy and Normal a torn picture (four pieces) can be put together for one more day.'),
 ('| Spider mother | spider cellar | Avoid. A guide calls weapons useless; two players say they killed a spider, probably the small one |',
  '| Spider mother | spider cellar | Avoid. A guide calls weapons useless and two players say they killed a spider, probably the small one; but an Android achievement asks you to shoot the big spider with the shotgun, so a shot has some effect (what exactly: not found) |'),
 ('| Hit her with the car | not found | | | | A player names the car as one way to get rid of her for a while (June 2023, translated); another had only heard of it and never managed it (January 2019) |',
  '| Hit her with the car | not found | | | | Works: an Android achievement is called "Crush Granny"; a player names the car as a way to get rid of her for a while (June 2023, translated). How long: not found |'),
])
edit('03-progression-and-economy.md', [
 ('The game has no levels, no coins, no experience points, no unlocks and no save.', 'The game has no levels, no coins, no experience points, no unlocks and no save; only the Android version got achievements, in May 2026.'),
 ('The missing piece is a sign of what you have done.', 'The missing piece is a sign of what you have done; on Android sixteen achievements fill it since May 2026 (table in `02`, section 7), on PC nothing does.'),
])
edit('05-story-and-characters.md', [
 ('The themes add a half see-through skeleton (Halloween) and a small Santa who walks through the living room (Christmas, `108-little-santa-christmas-theme-official.jpg`).',
  'The themes add a half see-through skeleton and a ghost that rises from a cauldron (Halloween), and a small Santa who comes out of a present and slaps you so that you drop your things (Christmas, `108-little-santa-christmas-theme-official.jpg`).'),
])
edit('04-art-and-look.md', [
 ('a small walking Santa, a Santa hat on the villain', 'a small walking Santa who slaps the player, a Santa hat on the villain'),
])
edit('12-sources.md', [
 ('| https://steamcommunity.com/app/962400/guides/?browsefilter=toprated | list of the fan guides |',
  '| https://steamcommunity.com/sharedfiles/filedetails/?id=3778988286 | a player\'s guide in Russian (August 2026): the sixteen Android achievements with their English texts, picture puzzle, Santa, cauldron ghost. Steam marks it as removed for breaking its rules but still showed the text |\n| https://steamcommunity.com/app/962400/guides/?browsefilter=toprated | list of the fan guides |'),
])
print('ok')
