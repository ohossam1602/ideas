from PIL import Image
import sys
B="/home/user/gmwork/games/036-amnesia-the-dark-descent/_work/"
for c in sys.argv[1:]:
    t=Image.open(B+f"cand/{c}.jpg").convert("RGB"); print(c,t.size); t.thumbnail((1000,640)); t.save(B+f"tmp/w{c}.jpg",quality=80)
