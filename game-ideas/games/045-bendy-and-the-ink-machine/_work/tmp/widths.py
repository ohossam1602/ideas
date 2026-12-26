from PIL import Image
import glob, os, collections
small = []
for p in sorted(glob.glob('images/*.jpg')):
    w, h = Image.open(p).size
    if w < 1280:
        small.append((os.path.basename(p), w, h))
print(len(small))
for s in small:
    print(s)
