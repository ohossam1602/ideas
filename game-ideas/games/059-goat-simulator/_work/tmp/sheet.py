import sys, glob
from PIL import Image, ImageDraw
def make(out, nums):
    W, H = 780, 439
    sheet = Image.new('RGB', (W*2, (H+22)*3), (0, 0, 0))
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(nums):
        f = glob.glob('images/%s-*.jpg' % n)[0]
        im = Image.open(f).convert('RGB')
        im.thumbnail((W, H))
        x, y = (i % 2)*W, (i//2)*(H+22)
        d.text((x+6, y+5), f.split('\\')[-1].split('/')[-1], fill=(255, 255, 0))
        sheet.paste(im, (x + (W-im.width)//2, y + 22 + (H-im.height)//2))
    sheet.save(out, quality=72)
make('_work/tmp/art-a.jpg', ['001','101','015','014','025','007'])
make('_work/tmp/art-b.jpg', ['043','048','040','060','076','078'])
make('_work/tmp/art-c.jpg', ['095','096','006','079','055','097'])
