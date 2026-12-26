base='D:/Omar Games/games/029-zoo-simulator/'
def sub(f,old,new,count=1):
    s=open(base+f,encoding='utf-8',newline='').read()
    c=s.count(old)
    if c!=count: print('PROBLEM',f,c,old[:60]); return
    open(base+f,'w',encoding='utf-8',newline='').write(s.replace(old,new))
    print('ok',f,old[:50])
f='12-sources.md'
sub(f,"| Steam's review interface for 2129220 (collected by the project's collector, `_work/reviews/`) |",
      "| https://store.steampowered.com/appreviews/2129220?json=1&filter=recent&language=all&purchase_type=all (Steam's review interface, fetched by the project's collector into `_work/reviews/`) |")
sub(f,'| https://steamcommunity.com/achievements/2129220 | 40 achievements, conditions, percentages for 26 |',
      '| https://steamcommunity.com/achievements/2129220 and https://steamcommunity.com/stats/2129220/achievements | 40 achievements, conditions of 26, their player shares |')
