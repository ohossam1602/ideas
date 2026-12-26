import glob
def rep(p,a,b,count=1):
    if len(p)==2: p=glob.glob(p+'-*.md')[0]
    t=open(p,encoding='utf-8',newline='').read()
    assert t.count(a)==count,(p,t.count(a),a[:80]); open(p,'w',encoding='utf-8',newline='').write(t.replace(a,b))
rep('02','shows an XP bar, the level, a face for the mood and money;','shows an XP bar, the level, a face (probably the mood, guess) and money;')
rep('07','XP bar, level, a face for the mood, money |','XP bar, level, a face (probably the mood, guess), money |')
rep('images/index.md','level 1, a face for mood and 1,000 $.','level 1, a face (probably the mood, guess) and 1,000 $.')
print('ok')
