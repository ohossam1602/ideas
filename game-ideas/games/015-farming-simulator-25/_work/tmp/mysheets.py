import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
fd = Path("D:/Omar Games/games/015-farming-simulator-25")
out = fd / "_work" / "tmp"
ps = sorted((fd / "images").glob("*.jpg"))
W, H, PAD, LAB = 760, 428, 6, 24
try:
    font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 17)
except Exception:
    font = ImageFont.load_default()
wanted = [int(a) for a in sys.argv[1:]]
ps = [p for p in ps if int(p.name[:3]) in wanted] if wanted else ps
for i in range(0, len(ps), 6):
    group = ps[i:i + 6]
    rows = (len(group) + 1) // 2
    sheet = Image.new("RGB", (2 * W + 3 * PAD, rows * (H + LAB + PAD) + PAD), "white")
    d = ImageDraw.Draw(sheet)
    for k, p in enumerate(group):
        x = PAD + (k % 2) * (W + PAD)
        y = PAD + (k // 2) * (H + LAB + PAD)
        with Image.open(p) as im:
            size = im.size
            im = im.convert("RGB")
            im.thumbnail((W, H), Image.LANCZOS)
            sheet.paste(im, (x + (W - im.width) // 2, y + LAB))
        d.text((x + 4, y + 3), f"{p.stem}   {size[0]}x{size[1]}", fill="black", font=font)
    name = out / f"k-{group[0].name[:3]}.jpg"
    sheet.save(name, "JPEG", quality=72, optimize=True)
    print(name)
