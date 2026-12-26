import os,sys,glob
from PIL import Image, ImageDraw
base=r'D:\Omar Games\games\027-pets-hotel\images'
out=r'D:\Omar Games\games\027-pets-hotel\_work\tmp\check2'
def find(n):
    return glob.glob(os.path.join(base,'%03d-*'%n))[0]
nums=[int(a) for a in sys.argv[2:]]
mode=sys.argv[1]
W,H=520,330
cols=3
rows=(len(nums)+cols-1)//cols
sheet=Image.new('RGB',(cols*W,rows*(H+22)),'black')
d=ImageDraw.Draw(sheet)
for i,n in enumerate(nums):
    p=find(n); im=Image.open(p).convert('RGB')
    w,h=im.size
    if mode=='br':
        c=im.crop((int(w*0.55),int(h*0.58),w,h))
    elif mode=='bot':
        c=im.crop((0,int(h*0.45),w,h))
    else:
        c=im
    c.thumbnail((W,H))
    x=(i%cols)*W; y=(i//cols)*(H+22)
    d.text((x+4,y+4),os.path.basename(p)+' %dx%d'%(w,h),fill='yellow')
    sheet.paste(c,(x,y+22))
sheet.save(os.path.join(out,mode+'-'+'_'.join(map(str,nums))[:60]+'.jpg'),quality=88)
print(os.path.join(out,mode+'-'+'_'.join(map(str,nums))[:60]+'.jpg'))
