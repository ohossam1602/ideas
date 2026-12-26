import glob
def rep(n,a,b,count=1):
    p=glob.glob(n+'-*.md')[0]; t=open(p,encoding='utf-8',newline='').read()
    assert t.count(a)==count,(n,t.count(a),a[:70]); open(p,'w',encoding='utf-8',newline='').write(t.replace(a,b))
rep('01','**Not simulated:** graphics inside processors (a card is always needed, cheapest 75 $), the front-panel pins one by one, memory channels, cable length and tidiness,','**Not simulated:** graphics inside processors (a card is always needed, cheapest 75 $), the front-panel pins one by one, which slot a memory stick sits in (two sticks in any slots run as two channels, N826), memory timings (N162, P144), cable length and tidiness,')
rep('01',"Players of the trade list these again and again (N162, 577 helpful votes).","Players who build PCs list gaps like these again and again (N162 with 577 helpful votes, P144).")
print('ok')
