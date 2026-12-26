base='D:/Omar Games/games/029-zoo-simulator/'
def sub(f,old,new,count=1):
    s=open(base+f,encoding='utf-8',newline='').read()
    c=s.count(old)
    if c!=count: print('PROBLEM',f,c,old[:60]); return
    open(base+f,'w',encoding='utf-8',newline='').write(s.replace(old,new))
    print('ok',f,old[:40])
sub('12-sources.md','| wishes; answer of the makers on what animals do |','| wishes (page 1 only: 15 of 19 comments read); answer of the makers on what animals do |')
