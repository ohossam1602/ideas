import io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
p = 'D:/Omar Games/games/033-coffee-caravan/12-sources.md'
t = open(p, encoding='utf-8', newline='').read()
E = [
 ('| https://apkpure.com/coffee-caravan/com.coffecaravan | Android page "coming soon" |',
  '| https://apkpure.com/coffee-caravan/com.coffecaravan | Android page "coming soon" |\n| https://visiongame.cz/studio/broccoli-games/ and https://visiongame.cz/hra/coffee-caravan/ | Czech database: the studio, its earlier small titles; game facts that agree with Steam |\n| https://www.databaze-her.cz/hry/coffee-caravan/ (with /odkazy/ and /zajimavosti/) | A Czech player\'s comment and the note on recorded sounds; nothing new |'),
 ('From 34 addresses, named one by one in `images/index.md`: Steam store (10), Game*Spark (12), Bonus Action (8), Famitsu (7), Gaming.net (2), CzechCrunch (1), 28 screenshots of players from the Steam community.',
  'From 44 addresses, named one by one in `images/index.md`: Steam store (10), Game*Spark (12), Bonus Action (8), Famitsu (7), Gaming.net (2), CzechCrunch (1), 38 screenshots of players from the Steam community.'),
 ('| https://steambase.io/ | Now an unrelated page | |',
  '| https://steambase.io/ | Now an unrelated page | |\n| https://www.truesteamachievements.com/ and https://steamhunters.com/ (achievement pages) | Refused | Their notes on how achievements are earned |\n| https://en.wikipedia.org/wiki/Coffee_Caravan and the Czech one | No article | Nothing; the game has no article |\n| https://impress.games/press-kit/broccoli-games/coffee-caravan | Opened, but empty without scripts | A press kit, if there is one |'),
]
for old, new in E:
    assert t.count(old) == 1, old[:60]
    t = t.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(t)
print('ok')
