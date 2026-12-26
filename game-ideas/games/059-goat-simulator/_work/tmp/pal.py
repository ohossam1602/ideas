from PIL import Image
import glob, statistics
def med(n, box):
    f = glob.glob('images/%s-*.jpg' % n)[0]
    im = Image.open(f).convert('RGB'); w, h = im.size
    c = im.crop((int(box[0]*w), int(box[1]*h), int(box[2]*w), int(box[3]*h))).resize((80, 80))
    px = list(c.getdata())
    r = [p[0] for p in px]; g = [p[1] for p in px]; b = [p[2] for p in px]
    return '#%02X%02X%02X' % (int(statistics.median(r)), int(statistics.median(g)), int(statistics.median(b)))
regions = [
 ('101 sky', '101', (0.45,0.02,0.60,0.15)), ('101 grass', '101', (0.72,0.80,0.95,0.98)), ('101 fence', '101', (0.05,0.55,0.20,0.66)),
 ('001 sky', '001', (0.35,0.02,0.55,0.15)), ('001 grass', '001', (0.02,0.80,0.25,0.95)),
 ('015 grass', '015', (0.05,0.62,0.30,0.75)),
 ('007 sky', '007', (0.05,0.02,0.40,0.15)), ('007 forest', '007', (0.75,0.55,0.95,0.70)),
 ('014 red wall', '014', (0.02,0.20,0.15,0.35)),
 ('025 sky', '025', (0.02,0.02,0.25,0.15)),
 ('043 cobbles', '043', (0.55,0.55,0.75,0.75)), ('043 roof', '043', (0.02,0.45,0.15,0.60)),
 ('048 sky', '048', (0.80,0.02,0.90,0.12)), ('048 snow', '048', (0.30,0.85,0.60,0.95)),
 ('060 sky', '060', (0.02,0.02,0.25,0.12)),
 ('076 floor', '076', (0.45,0.85,0.60,0.95)), ('076 coins', '076', (0.26,0.30,0.40,0.55)),
 ('078 rock', '078', (0.02,0.55,0.20,0.70)), ('078 sky', '078', (0.02,0.02,0.20,0.20)),
 ('055 sky', '055', (0.40,0.02,0.55,0.12)),
]
for name, n, box in regions:
    print(name, med(n, box), end='; ')
print()
# interface colours: most common strongly saturated pixels in areas of 015
im = Image.open(glob.glob('images/015-*.jpg')[0]).convert('RGB'); w,h = im.size
def top(box, cond):
    c = im.crop((int(box[0]*w), int(box[1]*h), int(box[2]*w), int(box[3]*h)))
    px = [p for p in c.getdata() if cond(p)]
    if not px: return None
    return '#%02X%02X%02X' % tuple(int(statistics.median(v)) for v in zip(*px))
print('score green', top((0.0,0.03,0.10,0.08), lambda p: p[1]>180 and p[1]>p[0]+30 and p[1]>p[2]+20))
print('magenta', top((0.34,0.16,0.66,0.27), lambda p: p[0]>150 and p[2]>150 and p[1]<90))
print('points gold', top((0.43,0.80,0.51,0.90), lambda p: p[0]>170 and p[1]>110 and p[2]<110))
print('multiplier blue', top((0.51,0.80,0.57,0.90), lambda p: p[2]>180 and p[0]<120))
print('combo name green', top((0.44,0.92,0.57,0.98), lambda p: p[1]>170 and p[0]<170 and p[2]<150))
