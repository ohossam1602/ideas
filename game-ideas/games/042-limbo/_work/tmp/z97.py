import sys
from pathlib import Path
from PIL import Image
FD = Path(sys.argv[1])
p = next((FD/"images").glob("097-*"))
im = Image.open(p).convert("L")
W,H = im.size
cr = im.crop((int(.30*W), int(.55*H), int(.60*W), H))
lut = [int(255*((v/255)**0.45)) for v in range(256)]
cr = cr.point(lut).resize((cr.width*3, cr.height*3), Image.LANCZOS)
out = FD/"_work"/"view"/"z97.jpg"
cr.save(out, "JPEG", quality=80)
print(out, cr.size)
