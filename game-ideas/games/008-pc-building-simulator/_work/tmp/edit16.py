import glob
def rep(n,a,b,count=1):
    p=glob.glob(n+'-*.md')[0]; t=open(p,encoding='utf-8',newline='').read()
    assert t.count(a)==count,(n,t.count(a),a[:80]); open(p,'w',encoding='utf-8',newline='').write(t.replace(a,b))
rep('00','13 August 2019 (PlayStation 4, Xbox One, Nintendo Switch) | Steam; PlayStation Store; Nintendo World Report |','13 August 2019 (PlayStation 4, Xbox One, Nintendo Switch; the UK PlayStation Store page shows 12 August 2019) | Steam; PlayStation Store; Xbox and Nintendo store pages; Nintendo World Report |')
rep('12','- **Sure:** dates, versions, prices and shares from Steam; quotes.','''- **Sure:** dates, versions, prices and shares from Steam; quotes.
- **From players\' own tools:** part prices, unlock levels, scores and watts come from a calculator that a player built with the game data of version 1.15.3 (address in section 2). We tested its score formula on 69 results of 2018 from another list; 67 fit within one point. It is not the studio\'s data.''')
print('ok')
