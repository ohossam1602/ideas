import sys,glob,os
from PIL import Image,ImageDraw
nums=sys.argv[1:]
files=[]
for n in nums:
    g=glob.glob('_work/view/%s-*.jpg'%n)
    files.append(g[0] if g else None)
k=0
for i in range(0,len(files),4):
    sheet=Image.new('RGB',(1280,722),(255,0,255))
    for j,f in enumerate(files[i:i+4]):
        if not f: continue
        im=Image.open(f).convert('RGB'); im.thumbnail((639,360),Image.LANCZOS)
        x=(j%2)*641; y=(j//2)*362
        cell=Image.new('RGB',(639,360),(0,0,0)); cell.paste(im,((639-im.width)//2,(360-im.height)//2))
        d=ImageDraw.Draw(cell); d.rectangle([0,0,46,18],fill=(255,255,0)); d.text((4,3),nums[i+j],fill=(0,0,0))
        sheet.paste(cell,(x,y))
    k+=1; sheet.save('_work/tmp/q%02d.jpg'%k,quality=88)
print(k,'sheets')
