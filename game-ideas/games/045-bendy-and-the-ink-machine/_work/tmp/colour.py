"""Measure brightness, hue and main colours of the kept gameplay pictures, per chapter."""
import glob, math, os, colorsys
from PIL import Image

base = r'D:/Omar Games/games/045-bendy-and-the-ink-machine/images/'
sets = {
    'ch1': [2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 14, 15, 16, 18, 19],
    'ch2': [21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34],
    'ch3': [35, 36, 37, 38, 39, 40, 41, 42, 43, 45, 46, 47, 48, 50, 51, 52, 53, 54, 55],
    'ch4': [56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66],
    'ch5': [67, 69, 70, 71],
}
byn = {int(os.path.basename(f)[:3]): f for f in glob.glob(base + '*.jpg')}

def stats(nums):
    px = []
    per_lum = []
    for n in nums:
        im = Image.open(byn[n]).convert('RGB').resize((96, 54))
        data = list(im.getdata())
        per_lum.append(sum(0.2126 * r + 0.7152 * g + 0.0722 * b for r, g, b in data) / len(data))
        px += data
    lum = [0.2126 * r + 0.7152 * g + 0.0722 * b for r, g, b in px]
    mean = sum(lum) / len(lum)
    dark = sum(1 for v in lum if v < 40) / len(lum)
    sx = sy = sw = ssum = 0.0
    for r, g, b in px:
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        w = s * v
        sx += w * math.cos(h * 2 * math.pi)
        sy += w * math.sin(h * 2 * math.pi)
        sw += w
        ssum += s
    hue = math.degrees(math.atan2(sy, sx)) % 360
    mr, mg, mb = (sum(c[i] for c in px) / len(px) for i in range(3))
    pal = Image.new('RGB', (len(px), 1))
    pal.putdata(px)
    q = pal.quantize(colors=5, method=Image.Quantize.MEDIANCUT)
    cols = q.getpalette()[:15]
    counts = sorted(q.getcolors(), reverse=True)
    top = ', '.join('#%02x%02x%02x %d%%' % (cols[3*i], cols[3*i+1], cols[3*i+2], round(100 * c / len(px))) for c, i in counts)
    return mean, sorted(per_lum)[len(per_lum) // 2], dark, hue, ssum / len(px), '#%02x%02x%02x' % (round(mr), round(mg), round(mb)), top

allnums = []
for k, v in sets.items():
    m, med, dark, hue, sat, avg, top = stats(v)
    allnums += v
    print('%s n=%d meanlum=%.0f medianpic=%.0f dark=%.0f%% hue=%.1f sat=%.2f avg=%s | %s' % (k, len(v), m, med, 100 * dark, hue, sat, avg, top))
m, med, dark, hue, sat, avg, top = stats(allnums)
print('all n=%d meanlum=%.0f dark=%.0f%% hue=%.1f sat=%.2f avg=%s | %s' % (len(allnums), m, 100 * dark, hue, sat, avg, top))
