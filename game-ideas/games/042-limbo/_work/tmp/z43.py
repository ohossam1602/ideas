import sys
from pathlib import Path
from PIL import Image, ImageEnhance
FD = Path(sys.argv[1])
im = Image.open(next((FD/"images").glob("043-*"))).convert("RGB")
W,H = im.size
cr = im.crop((int(.24*W), int(.66*H), int(.40*W), int(.72*H)))
cr = ImageEnhance.Brightness(cr).enhance(2.2).resize((cr.width*6, cr.height*6), Image.LANCZOS)
cr.save(FD/"_work"/"view"/"z43.jpg", quality=80)
