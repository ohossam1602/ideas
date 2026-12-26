import re
p = r'D:/Omar Games/games/054-granny/12-sources.md'
s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
idx = open(r'D:/Omar Games/games/054-granny/images/index.md', encoding='utf-8').read()
ids = sorted(set(re.findall(r'steamcommunity\.com/sharedfiles/filedetails/\?id=(\d+)', idx)), key=int)
ids = [i for i in ids if i != '3004897607']
rows = '| https://steamcommunity.com/sharedfiles/filedetails/?id= followed by ' + ', '.join(ids) + ' | screenshots posted by players, ' + str(len(ids)) + ' pictures of the PC version (endings, pipe, sauna, effects, PC menus) |\n'
rep('| https://steamcommunity.com/sharedfiles/filedetails/?id=3004897607 | fan table "Granny 1.8 Presets": place of each item in the five sets; base of our own calculation |\n',
    '| https://steamcommunity.com/sharedfiles/filedetails/?id=3004897607 | fan table "Granny 1.8 Presets": place of each item in the five sets; base of our own calculation |\n| https://steamcommunity.com/app/962400/guides/?browsefilter=toprated | list of the fan guides |\n' + rows)
rep('the maker\'s official site: who he is, short texts, his own names for all figures, 9 pictures of the PC version |', 'the maker\'s official site: who he is, short texts, his own names for the figures, 9 pictures of the PC version |')
rep('name, maker, release, US price, needs of the PC, full shop text, numbers of reviews, tags, 9 pictures |', 'name, maker, release, US price, needs of the PC, full shop text, numbers of reviews, tags, 9 pictures |')
rep('downloads, stars, age mark, latest changes, maker\'s address in Sweden, player reviews, 6 pictures |', 'downloads, stars, age mark, latest changes, maker\'s address in Sweden, player reviews, 5 pictures |')
rep('all rooms and hidden ways (about version 1.7), 17 pictures |', 'all rooms and hidden ways (about version 1.7), 16 pictures |')
rep('items used once and their places, 11 pictures |', 'items used once and their places |')
rep('weapons and tools, 8 pictures |', 'weapons and tools, 3 pictures |')
rep('keys, what each opens, 7 pictures |', 'keys, what each opens, 6 pictures |')
rep('front door, car, locks by level, 8 pictures |', 'front door, car, locks by level, 5 pictures |')
rep('hiding, noise, tricks, view on the controls, 4 pictures |', 'hiding, noise, tricks, view on the controls, 3 pictures |')
rep('version 1.3: Extreme, teddy, back yard, 3 pictures |', 'version 1.3: Extreme, teddy, back yard, 2 pictures |')
rep('version 1.7: crow, sewer, freeze trap, 4 pictures |', 'version 1.7: crow, sewer, freeze trap, 1 picture |')
rep('very critical essay (24 Oct 2025), PC pictures after the Halloween update, 10 pictures |', 'very critical essay (24 Oct 2025), PC pictures after the Halloween update, 7 pictures |')
rep('| https://granny.en.uptodown.com/android and .../android/versions |', '| https://www.apkmirror.com/apk/dvloper/granny/granny-1-8-10-release/ | second source for "Added achievements" in 1.8.10 |\n| https://granny.en.uptodown.com/android and .../android/versions |')
rep('| https://granny.games/granny-1-8/ , https://onlineescaperoom.org/games/granny-1-8 | opened, but copy sites without maker or sources | not used for any fact |',
    '| https://granny.games/granny-1-8/ , https://onlineescaperoom.org/games/granny-1-8 | opened, but copy sites without maker or sources | not used for any fact |\n| https://playgama.com/blog/game-faqs/what-is-the-teddy-bear-used-for-in-granny/ , https://rawg.io/games/72790 , https://playtracker.net/game/62886 , https://www.gameskinny.com/p/56627 | opened; general text, another game or an empty list | the names of the Android achievements and the chest puzzle |')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok', len(ids))
