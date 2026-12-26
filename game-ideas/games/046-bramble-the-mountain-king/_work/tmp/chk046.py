import sys, pathlib
from PIL import Image, ImageDraw
base = pathlib.Path('D:/Omar Games/games/046-bramble-the-mountain-king')
files = sorted((base/'images').glob('*.jpg'))
want = set(sys.argv[1].split(','))
sel = [p for p in files if p.name[:3] in want]
ix = (base/'images'/'index.md').read_text('utf-8').splitlines()
W, H = 780, 439
for i in range(0, len(sel), 6):
    grp = sel[i:i+6]
    sheet = Image.new('RGB', (W*2, ((len(grp)+1)//2)*(H+24)), 'black')
    d = ImageDraw.Draw(sheet)
    for k, p in enumerate(grp):
        x, y = (k % 2)*W, (k//2)*(H+24)
        with Image.open(p) as im:
            im = im.convert('RGB'); im.thumbnail((W, H))
            sheet.paste(im, (x, y+24))
        d.text((x+6, y+6), p.stem, fill=(255, 255, 0))
    out = base/'_work'/'view'/f'chk-{i//6+1}.jpg'
    sheet.save(out, quality=82); print(out)
for p in sel:
    row = next((r for r in ix if p.name in r), '')
    c = row.split('|')
    print(p.name[:3], '|', c[3].strip() if len(c) > 3 else 'NOT IN INDEX', '|', c[4].strip()[:120] if len(c) > 4 else '')
