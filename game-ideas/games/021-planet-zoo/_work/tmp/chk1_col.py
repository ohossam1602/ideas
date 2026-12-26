import sys, os
from PIL import Image
base = sys.argv[1]
claims = {
 '063': ['#48503f','#576854','#b5d4e6'],
 '004': ['#48503f','#576854','#b5d4e6'],
 '010': ['#dcb585','#a37758','#3d382d','#d5e4ec'],
 '012': ['#d29d68','#7b5844'],
 '008': ['#c8cfd8','#a7b8c9','#61504d'],
 '009': ['#c8cfd8','#a7b8c9','#61504d'],
 '011': ['#355052','#5b787d','#d9e2e8'],
 '005': ['#061042','#0f39a3'],
 '015': ['#3e1e0e','#cf874e','#f8bc70'],
 '067': ['#323336','#908e9b'],
}
files = os.listdir(base)
for num, cols in claims.items():
    f = [x for x in files if x.startswith(num + '-')][0]
    im = Image.open(os.path.join(base, f)).convert('RGB').resize((320, 180))
    px = list(im.getdata())
    n = len(px)
    out = []
    for c in cols:
        r, g, b = int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)
        share = sum(1 for p in px if (p[0]-r)**2 + (p[1]-g)**2 + (p[2]-b)**2 < 18**2) / n
        out.append(f'{c}:{share*100:.1f}%')
    print(num, f[:40], ' '.join(out))
