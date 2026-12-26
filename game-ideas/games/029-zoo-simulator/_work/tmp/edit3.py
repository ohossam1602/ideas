base='D:/Omar Games/games/029-zoo-simulator/'
def sub(f,old,new,count=1):
    s=open(base+f,encoding='utf-8',newline='').read()
    c=s.count(old)
    if c!=count: print('PROBLEM',f,c,old[:60]); return
    open(base+f,'w',encoding='utf-8',newline='').write(s.replace(old,new))
    print('ok',f,old[:50])
sub('00-overview.md','19.99 USD, 16.79 EUR, 15.49 GBP. On this day 88% off: 2.39 USD until 4 January 2027 | Steam |',
    '19.99 USD, 16.79 EUR, 15.49 GBP. On this day 88% off: 2.39 USD until 4 January 2027 | Steam; EUR and GBP from the price table of steamdata.ai |')
