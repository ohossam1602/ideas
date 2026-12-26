from PIL import Image
im=Image.open("D:/Omar Games/games/054-granny/_work/view/"+__import__("sys").argv[1]).convert("RGB")
w,h=im.size
im.crop((int(w*0.25),int(h*0.05),int(w*0.80),int(h*0.95))).resize((int(w*0.55),int(h*0.9))).save("D:/Omar Games/games/054-granny/_work/tmp/chk054_crop.jpg",quality=90)
print(w,h)
