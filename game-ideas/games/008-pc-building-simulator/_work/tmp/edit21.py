import glob
def rep(n,a,b,count=1):
    p=glob.glob(n+'-*.md')[0]; t=open(p,encoding='utf-8',newline='').read()
    assert t.count(a)==count,(n,t.count(a),a[:80]); open(p,'w',encoding='utf-8',newline='').write(t.replace(a,b))
rep('03',"| Not used | no ads by the studio, no paid boxes, no daily tasks, no season pass.","| Not used | no ads by the studio, no boxes sold for real money (the mystery sets of parts in the IT Expansion are bought with game money, **not for ours**), no daily tasks, no season pass.")
print('ok')
