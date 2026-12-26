# contact sheet of the top right corner (progress box) of all pictures that may have a HUD
import json,os,sys
from PIL import Image, ImageDraw
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
c=json.load(open(os.path.join(root,"cand.json"),encoding="utf-8"))
tiles=[]
for r in c:
    p=os.path.join(root,"cand",r["id"]+".jpg")
    if not os.path.exists(p) and r.get("kept"):
        p=os.path.join(root,"..","images",r["kept"])
    if not os.path.exists(p): continue
    try: im=Image.open(p).convert("RGB")
    except Exception as e: continue
    w,h=im.size
    # box: right 27 percent, top 27 percent
    b=im.crop((int(w*0.72),0,w,int(h*0.26)))
    b=b.resize((320,int(320*b.size[1]/b.size[0])))
    # look for red pixels in the bar area
    px=b.load(); red=0; white=0
    for y in range(int(b.size[1]*0.15),int(b.size[1]*0.6)):
        for x in range(b.size[0]):
            R,G,B=px[x,y]
            if R>180 and G<110 and B<110: red+=1
    tiles.append((r["id"],r.get("kept") or "",red,b))
print(len(tiles))
sel=[t for t in tiles if t[2]>=8]
print([(t[0],t[2],t[1]) for t in sel])
cols=5
rows=(len(sel)+cols-1)//cols
if sel:
    H=max(t[3].size[1] for t in sel)+16
    S=Image.new("RGB",(cols*324,rows*H),(40,40,40)); d=ImageDraw.Draw(S)
    for i,t in enumerate(sel):
        x=(i%cols)*324; y=(i//cols)*H
        S.paste(t[3],(x,y+14)); d.text((x+2,y+1),t[0]+" "+t[1][:40],fill=(255,255,0))
    S.save(os.path.join(root,"tmp","hud-red.jpg"),quality=80)
