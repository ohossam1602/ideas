import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
FD = Path(sys.argv[1])
# number : (left, top, right, bottom as fractions of the picture, brightness factor)
C = {
 "015": (.34,.60,.60,.75,2.0), "020": (.55,.30,1.0,.72,2.6), "048": (.28,.35,.72,.62,3.0), "011": (.20,.55,.60,.90,2.0),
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
    out = FD/"_work"/"view"/f"zoom2-{s//6+1}.jpg"
    sh.save(out, "JPEG", quality=70)
    print(out)
