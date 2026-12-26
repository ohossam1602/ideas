p = 'D:/Omar Games/games/054-granny/12-sources.md'
s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
rep('| https://store.steampowered.com/news/app/962400/ |', '| https://steamcommunity.com/stats/962400/achievements | the page says that no statistics are available: the Steam version has no achievements |\n| https://store.steampowered.com/news/app/962400/ |')
rep('| https://apkcombo.com/granny/com.dvloper.granny/old-versions/ | refused |', '| https://twinfinite.net/?p=343403 | refused | unknown; it came up in a search on achievements and the chest puzzle |\n| https://apkcombo.com/granny/com.dvloper.granny/old-versions/ | refused |')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
