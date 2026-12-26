import glob
def rep(n,a,b,count=1):
    p=glob.glob(n+'-*.md')[0]; t=open(p,encoding='utf-8',newline='').read()
    assert t.count(a)==count,(n,t.count(a),a[:80]); open(p,'w',encoding='utf-8',newline='').write(t.replace(a,b))
rep('02',"bring two people of the HypeReach story together; get a band","bring two people of the HypeReach story together (Matchmaker, P684); get a band")
print('ok')
