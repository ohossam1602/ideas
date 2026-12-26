import glob
from PIL import Image
def med(p,box):
    im=Image.open(glob.glob(f'images/{p}-*.jpg')[0]).convert('RGB')
    w,h=im.size
    x0,y0,x1,y1=box
    reg=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h)))
    px=list(reg.getdata())
    r=sorted(a for a,b,c in px); g=sorted(b for a,b,c in px); b=sorted(c for a,b,c in px)
    m=len(px)//2
    print(p,box,'#%02x%02x%02x'%(r[m],g[m],b[m]))
med('095',(0.02,0.02,0.18,0.12)); med('095',(0.80,0.02,0.98,0.12))  # sky top
med('095',(0.02,0.35,0.18,0.45))  # sky low
med('095',(0.62,0.06,0.68,0.10))  # tower white
med('095',(0.90,0.78,0.93,0.82))  # white wall low right
med('095',(0.06,0.80,0.10,0.84))  # house wall
med('118',(0.05,0.30,0.20,0.60))  # wall
med('119',(0.02,0.30,0.20,0.45)); med('119',(0.55,0.25,0.62,0.30))
med('121',(0.02,0.02,0.20,0.20)); med('121',(0.45,0.62,0.55,0.66)); med('121',(0.42,0.77,0.47,0.79))
med('124',(0.62,0.20,0.72,0.35)); med('124',(0.30,0.85,0.36,0.87))
