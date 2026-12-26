base='D:/Omar Games/games/029-zoo-simulator/'
def sub(f,old,new,count=1):
    s=open(base+f,encoding='utf-8',newline='').read()
    c=s.count(old)
    if c!=count: print('PROBLEM',f,c,old[:60]); return
    open(base+f,'w',encoding='utf-8',newline='').write(s.replace(old,new))
    print('ok',f,old[:50])
f='12-sources.md'
sub(f,'"Mixed, 62% of 124", 24 pictures','"Mixed, 62% of 124"; 26 of the kept pictures')
sub(f,'list "What\'s changed in the full", sales |','list "What\'s changed in the full", sales; 36 of the kept pictures |')
sub(f,'"no spoken dialog", 12 pictures in 4K','"no spoken dialog"; 11 pictures in 4K kept')
sub(f,'the only real press test found; 6 pictures','the only real press test found; 5 pictures kept')
sub(f,'what the first film showed; 5 pictures','what the first film showed; no picture kept')
sub(f,'20 players\' pictures on steamcommunity.com, one address each in `images/index.md`','15 players\' pictures on steamcommunity.com, one address each in `images/index.md`')
