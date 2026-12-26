from PIL import Image
import shutil, pathlib
b = pathlib.Path(r"D:/Omar Games/games/036-amnesia-the-dark-descent/_work")
src = b / "cand" / "c184.jpg"
im = Image.open(src).convert("RGB")
print(im.size)
out = im.crop((760, 0, im.width, im.height))
out.save(b / "tmp" / "c184-cut.jpg", quality=90)
out.resize((out.width // 2, out.height // 2)).save(b / "tmp" / "c184-small.jpg", quality=80)
print(out.size)
