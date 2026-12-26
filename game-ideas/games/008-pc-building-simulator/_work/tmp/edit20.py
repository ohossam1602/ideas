import glob
def rep(n,a,b,count=1):
    p=glob.glob(n+'-*.md')[0]; t=open(p,encoding='utf-8',newline='').read()
    assert t.count(a)==count,(n,t.count(a),a[:80]); open(p,'w',encoding='utf-8',newline='').write(t.replace(a,b))
rep('01',"Bank interest on debt (see `03`), the card game in the first esports week (use an invented board-free skill game such as a puzzle race), and praise for cheating customers.","Bank interest on debt (see `03`), the card game in the first esports week (use an invented board-free skill game such as a puzzle race), the mystery sets of parts bought at Tim's bargain store (an unknown box for money is a loot box; show what is inside before the buy), and praise for cheating customers.")
rep('01',"| Spare parts | Tim sends half-finished PCs; boxes of used parts are offered about every two weeks | Namuwiki |","| Spare parts | Tim sends half-finished PCs; boxes of used parts are offered about every two weeks (with unknown content: **not for ours**) | Namuwiki; VGTimes (achievements) |")
print('ok')
