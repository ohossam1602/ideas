from PIL import Image,ImageDraw
import glob
nums=['026','027','029','030','032','033','034','042','048','059']
ims=[]
for n in nums:
    p=glob.glob(f'../images/{n}-*')[0]; im=Image.open(p).convert('RGB'); w,h=im.size
    c=im.crop((int(.22*w),int(.86*h),int(.78*w),int(.97*h))).resize((1400,int(1400*(.11*h)/(.56*w)))); ImageDraw.Draw(c).text((5,5),n,fill='yellow'); ims.append(c)
o=Image.new('RGB',(1400,sum(i.size[1] for i in ims)));y=0
for i in ims: o.paste(i,(0,y)); y+=i.size[1]
o.save('tmp/hud.jpg',quality=85); print(o.size)
