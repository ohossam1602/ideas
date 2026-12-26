import sys
from pathlib import Path
from PIL import Image
fd = Path(r"D:\Omar Games\games\053-hello-neighbor-2")
jobs = [("044", (0, 480, 420, 760), 3), ("078", (380,300,1920,760),1), ("013",(0,0,1920,360),1)]
for n, box, z in jobs:
    p = next((fd/"images").glob(n+"-*"))
    with Image.open(p) as im:
        c = im.convert("RGB").crop(box)
        c = c.resize((c.width*z, c.height*z), Image.LANCZOS)
        c.thumbnail((1280,1280))
        c.save(fd/"_work"/"tmp"/f"crop-{n}.jpg", quality=75)
        print(n, im.size, c.size)
