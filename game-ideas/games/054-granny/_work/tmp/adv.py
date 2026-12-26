base = 'D:/Omar Games/games/054-granny/'
def edit(fn, pairs):
    p = base + fn
    s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (fn, s.count(a), a)
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

# picture descriptions (index and keep list)
for fn in ['images/index.md', '_work/keep.txt']:
    edit(fn, [
      ('(our reading: ending of the pipe escape)', '(our reading: during the pipe escape; the aim dot shows that the player still steers)'),
      ('The last look goes back to the enemy, who is one step too late', 'A look back at the enemy, who is one step too late'),
      ('the little figure is a joke, not a threat', "the little figure looks like a joke, yet a player's guide says he slaps you so that you drop your item"),
      ('a petrol can marked GASOLINE, a screwdriver, a wooden stick, a red and a green key', 'a petrol can marked GASOLINE, a claw hammer, a screwdriver, a red and a green key'),
    ])

# art file
edit('04-art-and-look.md', [
 ('a red trap with a white snowflake', 'a red trap with a blue snowflake'),
 ('| Average brightness of our room pictures (themes and effects left out) | 12 to 32 % | 6 to 13 % |',
  '| Mean brightness of the picture centre, same places (our measure) | landing 25 % (`011`), backyard 23 % (`034`) | hall 7 % (`014`), same backyard 7 % (`035`); close-ups in the torch beam can be far brighter (`117`, `119`) |'),
])
s = open(base + '04-art-and-look.md', encoding='utf-8').read()
a = s.index('## Endings as pictures'); b = s.index('## Screen effects')
new = '''## Endings as pictures

| Ending | The picture we have | See |
|---|---|---|
| Front door | "The End" in white script; far off, between bare trees, the house with its lit porch | `110-door-escape-the-end.jpg` |
| Teddy brought to the cradle first | Granny on the porch steps with bat and teddy, Slendrina behind her in the open door | `111-teddy-ending-granny-and-slendrina.jpg` |
| Car | Granny stands in the broken garage opening, slabs of the wall on the ground | `112-car-escape-granny-left-behind.jpg` |
| Pipe | only the escape itself: the open pipe with the evening sky at its far end, and Granny bending at its mouth behind you. The aim dot is still on screen, so you still steer; the closing scene of this way is not pictured | `115-pipe-open-with-night-outside.jpg`, `113-pipe-escape-granny-reaches-after-you.jpg` |

The pictures of the door, teddy and car endings look back at the house or at Granny; how they move was not seen. Which picture belongs to which action is our reading, helped by the maker's note for version 1.3.2 (see `05`).

'''
s = s[:a] + new + s[b:]
open(base + '04-art-and-look.md', 'w', encoding='utf-8', newline='\n').write(s)

edit('02-content.md', [
 ('| Pipe (since 1.8) | climb in | `113`, `115` |', '| Pipe (since 1.8) | climb in | closing scene not pictured; `115` and `113` show the way into the pipe |'),
 ('one find | not pictured; how the puzzle is solved was not found |', "one find | not pictured; how the puzzle is solved was not found. One player's speed route takes chest 1 and finds the padlock key there (September 2023, translated; sets differ, so this is no general answer) |"),
 ('| any level |\n| Extreme bloody escape |', '| front door, any level except Practice |\n| Extreme bloody escape |'),
])
edit('05-story-and-characters.md', [
 ('or through the pipe (`113-pipe-escape-granny-reaches-after-you.jpg`)', 'or through the pipe (`113-pipe-escape-granny-reaches-after-you.jpg` shows the flight into it, not the closing scene)'),
 ('ghost rats in Nightmare.', 'ghost rats in Nightmare (a 2026 guide says Halloween too).'),
])
edit('01-gameplay.md', [
 ('| Rats (Nightmare only) | if they bite you or you step on them | No |',
  "| Rats (Nightmare; a 2026 player guide says Halloween too) | if they bite you or you step on them | No |\n| Little Santa (Christmas theme) | he slaps you and your item falls (player guide, August 2026) | No |"),
 ('| Jail door | attic | Break the camera first, or be locked in |',
  "| Jail door | attic | Break the camera first, or be locked in |\n| Bear traps | wherever she puts them down | Walk round them, or drop an item on one to disarm it (maker's note for version 1.2) |"),
 ('| Petrol can plus shot | knocks her out | | | | Then the car escape is gone |',
  '| Petrol can plus shot | 1:00 on screen in one picture (`122`), level not visible | | | | Then the car escape is gone |'),
 ('- Lock her in the sauna before fuelling the car.',
  '- Lock her in the sauna before fuelling the car.\n- On Extreme, stand behind a door, let her run past, then shut it behind her (a player, March 2025, translated).'),
 ('writes that on every other level she cannot catch a running player (March 2025, translated)', 'writes that on every other level you can play tag with her and she does not catch up (March 2025, translated)'),
])
edit('11-how-ours-could-be-better.md', [('- Chains of 13 to 18 things for one exit.', '- Chains of up to 18 things for one exit (7 to 18 in our count).')])
edit('07-controls-and-interface.md', [('(Default, Nightmare, Winter, Halloween)', '(Default, Nightmare, Christmas, Halloween; one review calls Christmas "Winter")')])
edit('09-what-players-disliked.md', [
 ('- **What exactly:** PC players hear no steps;', '- **What exactly:** many PC players hear no steps;'),
 ('(the Android version got sixteen in May 2026)', "(the Android version got them in May 2026; a player's guide lists sixteen)"),
])
edit('06-sound-and-music.md', [('- Players of the PC version say there are none:', '- Many players of the PC version say there are none:')])
edit('03-progression-and-economy.md', [('on Android sixteen achievements fill it since May 2026 (table in `02`, section 7), on PC nothing does.', "on Android achievements fill it since May 2026 (a player's guide of August 2026 lists sixteen, table in `02`, section 7), on PC nothing does.")])
edit('10-similar-games.md', [('| missing on PC; sixteen Android achievements since May 2026 |', "| missing on PC; on Android since May 2026 (sixteen in a player's guide) |")])
edit('00-overview.md', [
 ('| First release | Android 24 November 2017;', '| First release | Android 24 November 2017 (Granny Wiki; APKPure dates version 1.0 on 25 November);'),
 ('pictures 007 to 014 |', 'pictures 007, 008, 009 and 013 |'),
])
edit('12-sources.md', [(' Steam marks it as removed for breaking its rules but still showed the text |', ' |')])
print('ok')
