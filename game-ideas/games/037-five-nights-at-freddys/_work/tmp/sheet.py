from PIL import Image, ImageDraw
import glob,sys
out=sys.argv[1]; ids=sys.argv[2:]
W,H=780,440; cols=2; rows=(len(ids)+1)//2
S=Image.new('RGB',(W*cols,H*rows),(0,0,0)); D=ImageDraw.Draw(S)
for i,n in enumerate(ids):
    f=glob.glob('images/%s-*.jpg'%n)[0]
    im=Image.open(f).convert('RGB'); w,h=im.size; im.thumbnail((W,H-20))
    x,y=(i%2)*W,(i//2)*H
    S.paste(im,(x,y+20)); D.text((x+4,y+4),'%s %dx%d'%(f[7:],w,h),fill=(255,255,0))
S.save(out,quality=80)
print(out)
