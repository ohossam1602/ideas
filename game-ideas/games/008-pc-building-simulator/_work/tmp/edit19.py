import glob
def rep(n,a,b,count=1):
    p=glob.glob(n+'-*.md')[0]; t=open(p,encoding='utf-8',newline='').read()
    assert t.count(a)==count,(n,t.count(a),a[:80]); open(p,'w',encoding='utf-8',newline='').write(t.replace(a,b))
rep('00',"| Money and stars, levels 1 to 34 and more (the last parts open at 34), new parts,","| Money and stars, levels (new parts open from 1 to 34),")
rep('00',"interest on bank debt (10 $ a day below -1,000 $), a card game as one of the esports titles,","interest on bank debt (10 $ a day below -1,000 $), mystery sets of parts bought for money (like a loot box), a card game as one of the esports titles,")
print('ok')
