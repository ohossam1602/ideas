import io
p = r'D:/Omar Games/games/054-granny/02-content.md'
s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)

# pictures that were removed
rep('| Hidden area, lower level | weapon cabinet, drawers, boxes, coffin-like boxes to hide in | crossbow and three darts | `019`, `068` |',
    '| Hidden area, lower level | weapon cabinet, drawers, boxes, coffin-like boxes to hide in | crossbow and three darts | `019` |')
rep('| teddy; from 1.8 also finds behind this false wall | `054` |', '| teddy; from 1.8 also finds behind this false wall | not pictured |')
rep('| Abandoned closet | behind three planks | one find | `024` |', '| Abandoned closet | behind three planks | one find | not pictured |')
rep('| Playhouse (since 1.3) | machine with two cogwheel places | the cogwheel safe | `036`, `078` |', '| Playhouse (since 1.3) | machine with two cogwheel places | the cogwheel safe | `036` |')
rep('| second wire, safe; Granny starts here | `037` to `040` |', '| second wire, safe; Granny starts here | `037` to `039` |')
rep('| Tunnel and hidden room | crates in front, table with a prisoner\'s letter | link to the yard; barred on Extreme | `041` |',
    '| Tunnel and hidden room | crates in front, table with a prisoner\'s letter; earth walls with pale door frames | link to the yard; barred on Extreme | `041`, `109`, `131` (our reading that these two show the tunnel) |')
rep('| exit 2 | `042`, `043` |', '| exit 2 | `042` |')
rep('| Sauna (since 1.4) | bench, plank for the door, switch | locks Granny in | `045` |', '| Sauna (since 1.4) | bench, plank for the door, switch | locks Granny in | `119` |')
rep('| link between yard (one way down) and crow rooms | `025`, `026` |', '| link between yard (one way down) and crow rooms | `026` |')
rep('| one find; 4-pin key opens the door | `057`, `058` |', '| one find; 4-pin key opens the door | `057`, `107` |')
rep('| Pipe room | two metal doors with padlock, chain and lever | exit 3 | not pictured |', '| Pipe room | two metal doors with padlock, chain and lever | exit 3 | `114`, `115` |')
rep('(Halloween: since 28 October 2025', '(Halloween: since 28 October 2025') if False else None
rep('walking skeleton, Granny as witch, `089` to `094`)', 'walking skeleton, Granny as witch, `089`, `090`, `093`, `094`)')

# teddy
rep('Grey vase, blue vase, note, teddy (since 1.3). With the teddy in your hand you hear Granny\'s heartbeat when she is close (Newsweek, 2018). Loose cans, paint tins and a dressmaker\'s dummy also fall over.',
    'Grey vase, blue vase, note, teddy (since 1.3). With the teddy in your hand you hear Granny\'s heartbeat when she is close (Newsweek, 2018), and her eyes can turn red (`125`; a fan wiki names the teddy as the cause, search result only). Put into the cradle it brings Slendrina and changes one ending (section 5). Loose cans, paint tins and a dressmaker\'s dummy also fall over; one painting falls when you pass it (a player, January 2019).')

# endings
old_end = s[s.index('## 5. Endings'):s.index('## 6. Levels, switches and themes')]
new_end = '''## 5. Endings

| Good endings | How | Picture |
|---|---|---|
| Door | all locks off, master key | `110` |
| Door with the teddy delivered | put the teddy into the cradle first: a second "The End" scene (maker's note for version 1.3.2, April 2018) | `111` (our reading) |
| Car (since 1.5) | ram the wall three times, drive off. The teddy changes nothing here (a player, November 2019) | `047`, `112` |
| Pipe (since 1.8) | climb in | `113`, `115` |

| Bad endings and death scenes | When | Picture |
|---|---|---|
| Hit with the bat | each lost day | `050` |
| Pulled from a hiding place | she saw you | none |
| Guillotine | after the last day | `049` |
| Run over by the car in the garage (since 1.6) | after the last day | `048` |
| Thrown into a basement, where she comes for you | after the last day (a player, January 2019) | none |
| Halloween version as a witch | October theme | `093`, `094` |
| Fall through the attic floor, spider, spider mother | any time | none |

The maker's notes name a second game-over scene in version 1.3.2 (April 2018), a new one in 1.6 and another in 1.7.3, without saying what they show. The PC version got new game-over scenes in December 2018 and December 2020 (Steam news). The complete list was not found. BlueStacks calls the teddy the way to a "secret ending". Players count the endings as three good and four bad (June 2021) or two good and three deadly (April 2021).

'''
s = s.replace(old_end, new_end)

# version table
old_v = s[s.index('## 8. How the house grew'):s.index('## 9. What is missing in this list')]
new_v = '''## 8. How the house grew

Android version numbers; text from the maker's own change notes unless another source is named.

| Version | Added |
|---|---|
| 1.0 (25 Nov 2017) | first release, the locked house; no change note |
| 1.0.5 (30 Nov 2017) | a "Darker" button; Granny's voice changed slightly |
| 1.1 (3 Jan 2018) | bigger house, more objects, "Now you have the opportunity to defend yourself against Granny." (the crossbow, our reading), Easy level |
| 1.2 (12 Feb 2018) | bigger house, Hard level with an extra lock, bonus day on Easy and Normal, dropped items disarm bear traps, "Granny's got legs :)" |
| 1.3 (30 Mar 2018) | more places and objects, Extreme with an extra lock. Newsweek adds: yard, playhouse, well, melon, guillotine, teddy |
| 1.3.2 (25 Apr 2018) | second "Game Over" and second "The End" scene, all locks as an option on every level, harder Extreme, darker textures, some new sounds |
| 1.4 (29 May 2018) | bigger house, "another way to defend yourself", more items (Newsweek: garage, sauna, shotgun) |
| 1.5 (22 Aug 2018) | Practice, car escape, pet spider, book room (Newsweek); Granny stays away longer after a shotgun hit |
| 1.6 (11 Dec 2018) | Nightmare, stair closet, pepper spray, quality settings, one more death scene, Christmas look |
| 1.6.1 (21 Jan 2019) | rats in Nightmare |
| 1.7 (12 Mar 2019) | crow rooms, sewer, freeze trap, round car; one more death scene in 1.7.3 (April) |
| 1.7.4 to 1.7.9 (Nov 2020 to Jan 2021) | player a little faster, smaller joystick, Christmas look |
| 1.8 (23 Nov 2022; PC 14 July 2023) | spider cellar, pipe escape, chain cutter, wooden stick; you no longer drop your item when you fall; Granny no longer returns beside you |
| 1.8.6 to 1.8.8 (Oct to Dec 2025) | Halloween theme, limping switch, spider mother gone from Practice, Christmas theme |
| 1.8.10 (11 May 2026) | achievements |
| 1.8.13 (12 Nov 2026) | Granny can no longer catch you in Practice; brighter Christmas theme, new menu pictures |

(Dates, numbers and notes: APKPure version pages; Google Play for the newest. Rooms named for 1.3, 1.4, 1.5 and 1.7: Newsweek.)

'''
s = s.replace(old_v, new_v)
rep('About 18 of the 66 counted items (see above), the content of versions 1.1 and 1.2, the exact chest puzzle,', 'About 18 of the 66 counted items (see above), the rooms and items added by versions 1.1 and 1.2 (the maker only says the house grew), the exact chest puzzle,')
rep('| Spider cellar | stone corridors', '| Spider cellar | stone corridors') if False else None
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
