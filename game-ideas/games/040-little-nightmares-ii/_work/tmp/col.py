from PIL import Image
import glob,os
groups={'forest':[13,14,15,23,24,27,28],'house':[16,17,19,20,21,22,29],'school':list(range(34,47))+[48,49,50],'hospital':list(range(52,58))+list(range(59,71)),'city':list(range(72,84))+[86,87],'tower':[88,89,90,91]}
for g,ns in groups.items():
    tot=0;av=0;blk={0.08:0,0.10:0,0.12:0};br=0;n=0
    for k in ns:
        f=glob.glob('../../images/%03d-*.jpg'%k)
        if not f: continue
        im=Image.open(f[0]).convert('L').resize((320,180))
        px=list(im.getdata())
        # drop letterbox rows of pure black
        px=[p for p in px if p>0]
        av+=sum(px)/len(px)/255; n+=1
        for t in blk: blk[t]+=sum(1 for p in px if p<t*255)/len(px)
        br+=sum(1 for p in px if p>0.5*255)/len(px)
    print(g,n,'avg %.0f%%'%(100*av/n),'black<8/10/12%%: %.0f %.0f %.0f'%tuple(100*blk[t]/n for t in blk),'bright>50%%: %.1f'%(100*br/n))
