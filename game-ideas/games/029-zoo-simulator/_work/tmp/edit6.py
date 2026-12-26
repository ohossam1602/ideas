base='D:/Omar Games/games/029-zoo-simulator/'
def sub(f,old,new,count=1):
    s=open(base+f,encoding='utf-8',newline='').read()
    c=s.count(old)
    if c!=count: print('PROBLEM',f,c,old[:60]); return
    open(base+f,'w',encoding='utf-8',newline='').write(s.replace(old,new))
    print('ok',f,old[:50])
sub('01-gameplay.md','The makers count them as the main hint for what to do next.',
    'The makers\' diary of 19 September 2023 says that acting on them raises the zoo\'s rating and ignoring them may stall it.')
