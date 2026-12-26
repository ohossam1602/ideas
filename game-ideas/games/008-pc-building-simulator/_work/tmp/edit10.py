import glob
def rep(n,a,b):
    p=glob.glob(n+'-*.md')[0]; t=open(p,encoding='utf-8',newline='').read()
    assert t.count(a)==1,(n,t.count(a),a[:60]); open(p,'w',encoding='utf-8',newline='').write(t.replace(a,b))
rep('05','| 13 March | wants a PC with 3DMark 4,200, for 1,000 $ in all |','| 13 March | wants a PC with 3DMark 4,200, no other wishes |')
rep('05','| 19 March | second PC, 4,800 points;','| 19 March | second PC, 4,800 points for 1,000 $;')
rep('02','| Physicist Giovanna Sciarra | 13 | 1,000 $ PCs with 3DMark 4,200, 4,800, 6,000 |','| Physicist Giovanna Sciarra | 13 | PCs with 3DMark 4,200, 4,800 (for 1,000 $) and 6,000 |')
rep('03','| Story pay | physicist 540, 1,000, 500 $; prince 0, 0, then **4,000 $**; esports boy 1,900 $ for the last PC |','| Story sums | physicist budgets of 540, 1,000 and 500 $; the prince pays no labour twice, then **4,000 $**; the esports boy has a budget of 1,900 $ for his last PC |')
print('ok')
