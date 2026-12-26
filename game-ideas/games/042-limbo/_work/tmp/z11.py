import sys
from pathlib import Path
from PIL import Image, ImageEnhance
FD = Path(sys.argv[1])
im = Image.open(next((FD/"images").glob("011-*"))).convert("RGB")
W,H = im.size
print(W,H)
im.resize((960, int(960*H/W)), Image.LANCZOS).save(FD/"_work"/"view"/"z11.jpg", quality=82)
