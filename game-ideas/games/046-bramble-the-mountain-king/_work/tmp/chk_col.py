from PIL import Image
import colorsys,sys,glob,os
for n in ["094","090","087","088","033","056","045","061","015"]:
    f=glob.glob(r"D:/Omar Games/games/046-bramble-the-mountain-king/images/%s-*.jpg"%n)[0]
    im=Image.open(f).convert("RGB").resize((160,90))
    px=list(im.getdata())
    L=sum(colorsys.rgb_to_hls(*(c/255 for c in p))[1] for p in px)/len(px)
    V=sum(max(p)/255 for p in px)/len(px)
    S=sum(colorsys.rgb_to_hsv(*(c/255 for c in p))[1] for p in px)/len(px)
    q=im.quantize(6).convert("RGB"); cols=sorted(q.getcolors(10000),reverse=True)
    print(n,"lightness %.0f%% value %.0f%% sat %.0f%%"%(L*100,V*100,S*100),["#%02x%02x%02x"%c for _,c in cols])
