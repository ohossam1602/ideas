import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
FD = Path(sys.argv[1])
# number : (left, top, right, bottom as fractions of the picture, brightness factor)
C = {
 "008": (.45,.55,.85,.97,1.6), "018": (.28,.20,.78,.85,2.0), "022": (.36,.45,.60,.72,2.6), "025": (.30,.10,.66,.80,2.0),
 "026": (.33,.35,.75,.82,1.2), "029": (.28,.00,.75,.55,1.2),
 "031": (.20,.45,.75,.98,1.8), "034": (.40,.35,.75,.85,1.8), "039": (.22,.00,.70,.62,1.2), "041": (.22,.55,.75,1.0,2.4),
 "043": (.18,.30,.85,.80,1.8), "047": (.33,.28,.72,.80,1.8),
 "050": (.08,.12,.92,.78,1.4), "053": (.08,.28,.82,.88,1.6), "054": (.18,.30,.92,1.0,1.8), "055": (.32,.45,.76,.85,1.8),
 "056": (.22,.40,.78,.98,2.2), "071": (.22,.28,.80,1.0,2.4),
 "079": (.30,.35,.90,.95,2.4), "085": (.30,.04,.86,.85,1.2), "095": (.25,.28,.80,.92,2.0), "097": (.28,.42,.74,1.0,3.0),
 "096": (0,0,1,1,1.8), "012": (.25,.25,.85,.85,1.2),
}
font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 18)
CW, CH, LB = 640, 420, 24
keys = list(C)
for s in range(0, len(keys), 6):
    six = keys[s:s+6]
    sh = Image.new("RGB", (CW*2+8, ((len(six)+1)//2)*(CH+LB)), (90,0,0))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(six):
        p = next((FD/"images").glob(k+"-*"))
        l,t,r,b,br = C[k]
        with Image.open(p) as im:
            im = im.convert("RGB"); W,H = im.size
            cr = im.crop((int(l*W), int(t*H), int(r*W), int(b*H)))
            cr = ImageEnhance.Brightness(cr).enhance(br)
            f = min(CW/cr.width, CH/cr.height)
            cr = cr.resize((int(cr.width*f), int(cr.height*f)), Image.LANCZOS)
        X, Y = (i%2)*(CW+8), (i//2)*(CH+LB)
        d.rectangle((X, Y, X+CW, Y+LB+CH), fill=(0,0,0))
        sh.paste(cr, (X+(CW-cr.width)//2, Y+LB+(CH-cr.height)//2))
        d.text((X+4, Y+2), p.stem, fill="yellow", font=font)
    out = FD/"_work"/"view"/f"crops-{s//6+1}.jpg"
    sh.save(out, "JPEG", quality=70)
    print(out)
