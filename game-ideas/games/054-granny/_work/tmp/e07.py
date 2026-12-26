p = r'D:/Omar Games/games/054-granny/07-controls-and-interface.md'
s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
rep('| Start options | level with three short lines',
    '| Main menu (PC) | the same scene in the colours of the chosen theme; only two words, Play and Quit | `129-main-menu-pc-nightmare.jpg`, `130-main-menu-pc-halloween.jpg` |\n| Start options | level with three short lines')
open(p, 'w', encoding='utf-8', newline='\n').write(s)

p = r'D:/Omar Games/games/054-granny/06-sound-and-music.md'
s = open(p, encoding='utf-8').read()
rep('- One likes it: "it catches you off guard".',
    '- One likes it: "it catches you off guard".\n\nNot everyone misses them: a PC player of January 2019 found "being able to hear Granny shuffling around at random times is cool", and a review of July 2026 speaks of "Hearing her footsteps getting closer while you\'re hiding in a wardrobe". The complaints in our sample date from 2021 to 2025, so the steps may be quiet, or differ between versions (guess).')
open(p, 'w', encoding='utf-8', newline='\n').write(s)

p = r'D:/Omar Games/games/054-granny/05-story-and-characters.md'
s = open(p, encoding='utf-8').read()
rep('| The ghost | Put the blood-stained teddy into the cradle and Slendrina appears in white mist. Nothing happens to you | `055-slendrina-at-the-cradle.jpg` |',
    '| The ghost | Put the blood-stained teddy into the cradle and Slendrina appears in white mist. Nothing happens to you. While you carry the teddy, Granny\'s eyes can turn red (`125-red-eyes-while-you-hold-the-teddy.jpg`) | `055-slendrina-at-the-cradle.jpg`; picture `125`; a fan wiki names the teddy as the cause (search result only) |')
rep('| Good ends | You leave by the door, by car while Granny watches, or through the pipe | Newsweek 2018; guides |',
    '| Good ends | You leave by the door (`110-door-escape-the-end.jpg`), by car while Granny watches (`112-car-escape-granny-left-behind.jpg`), or through the pipe (`113-pipe-escape-granny-reaches-after-you.jpg`) | Newsweek 2018; guides; pictures |\n| The second door end | If the teddy was "delivered", a second "The End" scene plays: Granny on the porch steps with bat and teddy, Slendrina behind her in the door (`111-teddy-ending-granny-and-slendrina.jpg`). The car end stays the same | maker\'s note for version 1.3.2; which picture belongs to it is our reading; a player, November 2019 |')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
