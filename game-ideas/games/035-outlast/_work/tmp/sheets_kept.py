# -*- coding: utf-8 -*-
"""Light contact sheets of the kept pictures (12 per sheet, labelled by number), to check index.md against them."""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(r"D:\Omar Games\games\035-outlast")
files = sorted(p for p in (ROOT / "images").iterdir() if p.suffix.lower() in (".jpg", ".jpeg", ".png"))
W, H, COLS, ROWS, BAR = 420, 244, 3, 4, 20
try:
    font = ImageFont.truetype("arialbd.ttf", 16)
except OSError:
    font = ImageFont.load_default()
per = COLS * ROWS
for s in range((len(files) + per - 1) // per):
    sheet = Image.new("RGB", (W * COLS, (H + BAR) * ROWS), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for i, p in enumerate(files[s * per:(s + 1) * per]):
        x, y = (i % COLS) * W, (i // COLS) * (H + BAR)
        with Image.open(p) as im:
            size = im.size
            im = im.convert("RGB")
            im.thumbnail((W - 4, H - 2))
            sheet.paste(im, (x + (W - im.width) // 2, y + BAR + (H - im.height) // 2))
        d.text((x + 4, y + 2), f"{p.name[:44]}  [{size[0]}x{size[1]}]", fill=(0, 0, 0), font=font)
    out = ROOT / "_work" / "tmp" / f"kept-{s + 1:02d}.jpg"
    sheet.save(out, quality=72)
    print(out)
