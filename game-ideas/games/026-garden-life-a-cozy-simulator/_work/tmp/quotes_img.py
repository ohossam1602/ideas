from PIL import Image
import glob
root = "."
names = ["001-", "057-", "066-", "034-", "036-", "049-"]
tiles = []
for n in names:
    p = glob.glob(root + "/images/" + n + "*")[0]
    im = Image.open(p).convert("RGB")
    im = im.resize((800, int(800 * im.height / im.width)), Image.LANCZOS)
    tiles.append(im)
h = max(t.height for t in tiles)
W = Image.new("RGB", (1600, h * 3), "white")
for i, t in enumerate(tiles):
    W.paste(t, ((i % 2) * 800, (i // 2) * h))
W.save("_work/tmp/quotes.jpg", quality=85)
print(W.size)
