import sys, os, glob
from PIL import Image, ImageDraw
root = sys.argv[1]; out = sys.argv[2]; nums = sys.argv[3].split(',')
cw, ch = 780, 440
cells = []
for n in nums:
    f = glob.glob(os.path.join(root, 'images', n + '-*.jpg'))[0]
    im = Image.open(f).convert('RGB'); w, h = im.size
    im.thumbnail((cw, ch - 18))
    cells.append((os.path.basename(f) + '  %dx%d' % (w, h), im))
rows = (len(cells) + 1) // 2
sheet = Image.new('RGB', (cw * 2, ch * rows), 'black')
d = ImageDraw.Draw(sheet)
for i, (label, im) in enumerate(cells):
    x, y = (i % 2) * cw, (i // 2) * ch
    d.text((x + 4, y + 3), label, fill='yellow')
    sheet.paste(im, (x, y + 18))
sheet.save(out, quality=78)
print(out)
