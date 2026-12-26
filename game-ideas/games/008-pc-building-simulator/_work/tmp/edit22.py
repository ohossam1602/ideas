import glob
def rep(n,a,b,count=1):
    p=glob.glob(n+'-*.md')[0]; t=open(p,encoding='utf-8',newline='').read()
    assert t.count(a)==count,(n,t.count(a),a[:80]); open(p,'w',encoding='utf-8',newline='').write(t.replace(a,b))
rep('03',"| Water loop | about 500 $ for the processor; cards with block 600 to 700 $ | Namuwiki |","| Water loop | about 500 $ for the processor; cards that come with a block from 650 $ (GTX 1070) to 2,000 $ (RTX 3090) | Namuwiki; database |")
rep('01',"block, radiator and tank cost at least about 500 $; cards with blocks 600 to 700 $ |","block, radiator and tank cost at least about 500 $; cards that come with a block start near 650 $ |")
print('ok')
