import sys,os,colorsys
try:
    from PIL import Image
except Exception as e:
    print('no PIL',e); sys.exit()
d=r"D:\Omar Games\games\046-bramble-the-mountain-king\images"
groups={
 '1 bedroom':['004','005','006'],
 '2 forest night':['008','022'],
 '3 gnome forest':['012','014','015','019','021'],
 '5 troll fog':['026','024','031'],
 '5 butcher':['027','028','029'],
 '6 pond day':['040','041','043'],
 '6 cave':['046','047'],
 '6 naecken':['048','050','051'],
 '7 memory':['055'],
 '8 bramble':['056','057'],
 '10 swamp sunset':['059','061'],
 '10 swamp night':['063','064','062'],
 '11 library':['068'],
 '12 grove':['069','072'],
 '13 village':['075','077','078'],
 '14 pesta':['087','088'],
 '15 summit':['090'],
 '16 hall':['091','095'],
 '16 prince room':['092','093'],
 '16 forge':['094'],
 '16 king':['096','098','099'],
}
files={f[:3]:f for f in os.listdir(d) if f.endswith('.jpg')}
for g,ids in groups.items():
    ims=[]
    for i in ids:
        im=Image.open(os.path.join(d,files[i])).convert('RGB').resize((160,90))
        ims.append(im)
    w=Image.new('RGB',(160,90*len(ims)))
    for k,im in enumerate(ims): w.paste(im,(0,90*k))
    q=w.quantize(colors=6,method=Image.MEDIANCUT)
    pal=q.getpalette()[:18]; cnt=sorted(q.getcolors(),reverse=True)
    px=list(w.getdata()); lum=sum(0.2126*r+0.7152*gg+0.0722*b for r,gg,b in px)/len(px)/255
    sat=sum(colorsys.rgb_to_hsv(r/255,gg/255,b/255)[1] for r,gg,b in px)/len(px)
    print(f"{g:16s} light {lum:4.0%} sat {sat:4.0%} ", ' '.join('#%02x%02x%02x(%d%%)'%(*pal[c*3:c*3+3],round(100*n/len(px))) for n,c in cnt))
