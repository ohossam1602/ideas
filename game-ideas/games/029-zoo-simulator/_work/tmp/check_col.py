from PIL import Image
import glob
def near(img, hexs, tol=14):
    im=Image.open(glob.glob('images/'+img+'-*.jpg')[0]).convert('RGB').resize((480,270))
    px=list(im.getdata()); 
    out=[]
    for h in hexs:
        r,g,b=(int(h[i:i+2],16) for i in (0,2,4))
        n=sum(1 for p in px if abs(p[0]-r)<=tol and abs(p[1]-g)<=tol and abs(p[2]-b)<=tol)
        out.append((h, round(100*n/len(px),2)))
    print(img,out)
near('061',['C9B694','DBC8AA','9AE0FE'])
near('048',['C9B694','DBC8AA','A0DDF6'])
near('086',['535537','85684B'])
near('016',['402618','81583A'])
