from PIL import Image, ImageDraw
import glob,os
skip={'c017','c041','c043','c056','c060','c047'}
fs=[f for f in sorted(glob.glob('/home/claude/gmwork/games/101-viewfinder/_work/view/c*.jpg')) if os.path.basename(f)[:4] not in skip]
d='/home/claude/gmwork/games/101-viewfinder/_work/tmp/'
for k in range(0,len(fs),4):
    M=Image.new('RGB',(1564,940),'white');D=ImageDraw.Draw(M)
    for j,f in enumerate(fs[k:k+4]):
        im=Image.open(f).convert('RGB');im.thumbnail((778,440));x=(j%2)*782;y=(j//2)*470
        M.paste(im,(x,y+24));D.text((x+4,y+4),os.path.basename(f)[:4],fill='black',font_size=18)
    M.save(d+'m%02d.jpg'%(k//4+1),quality=80)
print(len(fs))
