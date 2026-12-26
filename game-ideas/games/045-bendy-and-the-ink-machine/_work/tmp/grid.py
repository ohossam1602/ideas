"""Small grids of the kept pictures, to check the sentences in images/index.md."""
import glob, os
from PIL import Image, ImageDraw

base = r'D:/Omar Games/games/045-bendy-and-the-ink-machine'
files = sorted(glob.glob(base + '/images/*.jpg'))
cw, ch, lab = 392, 220, 14
for n in range(0, len(files), 12):
    part = files[n:n + 12]
    sheet = Image.new('RGB', (cw * 4, (ch + lab) * 3), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(part):
        im = Image.open(f).convert('RGB')
        im.thumbnail((cw - 4, ch))
        x, y = (i % 4) * cw, (i // 4) * (ch + lab)
        sheet.paste(im, (x + (cw - im.width) // 2, y + lab))
        d.text((x + 3, y + 1), os.path.basename(f)[:58], fill=(0, 0, 0))
    out = base + '/_work/tmp/grid-%02d.jpg' % (n // 12 + 1)
    sheet.save(out, quality=72)
    print(out)
