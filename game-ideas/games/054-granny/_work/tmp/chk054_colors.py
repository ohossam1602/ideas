from PIL import Image
im=Image.open("D:/Omar Games/games/054-granny/images/042-garage-with-new-car.jpg").convert("RGB")
w,h=im.size
# crop away emulator frame and buttons roughly
crop=im.crop((int(w*0.35),int(h*0.10),int(w*0.95),int(h*0.85)))
q=crop.resize((300,200)).quantize(colors=6,method=Image.Quantize.MEDIANCUT)
pal=q.getpalette()
cnt=sorted(q.getcolors(),reverse=True)
tot=sum(c for c,_ in cnt)
for c,i in cnt:
    r,g,b=pal[i*3:i*3+3]
    print("#%02x%02x%02x"%(r,g,b), round(100*c/tot))
targets=[(0x54,0x4f,0x47),(0x6c,0x67,0x5f),(0xa6,0xa2,0x9c)]
px=list(im.getdata())
for t in targets:
    n=sum(1 for p in px if sum((a-b)**2 for a,b in zip(p,t))<=12**2)
    print("near","#%02x%02x%02x"%t, round(100*n/len(px),2),"% of picture")
