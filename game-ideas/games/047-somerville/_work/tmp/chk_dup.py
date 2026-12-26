import glob, os, sys
from PIL import Image, ImageChops
sys.stdout.reconfigure(encoding='utf-8')
files = sorted(glob.glob('D:/Omar Games/games/047-somerville/images/*.jpg')+glob.glob('D:/Omar Games/games/047-somerville/images/*.png'))
def prep(f):
    im = Image.open(f); im.draft('L', (640, 360)); g = im.convert('L')
    bb = g.point(lambda v: 255 if v > 8 else 0).getbbox()
    return g.crop(bb) if bb else g
def dhash(g, s=16):
    t = g.resize((s+1, s), Image.LANCZOS); p = list(t.getdata())
    bits = 0
    for y in range(s):
        for x in range(s):
            bits = (bits << 1) | (p[y*(s+1)+x] > p[y*(s+1)+x+1])
    return bits
H = [(os.path.basename(f), dhash(prep(f))) for f in files]
pairs = []
for i in range(len(H)):
    for j in range(i+1, len(H)):
        d = bin(H[i][1] ^ H[j][1]).count('1')
        if d <= 50: pairs.append((d, H[i][0], H[j][0]))
print(len(H), 'files')
for p in sorted(pairs)[:15]: print(p)
