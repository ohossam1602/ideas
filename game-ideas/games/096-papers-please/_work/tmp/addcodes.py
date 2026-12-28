import sys
s=sys.argv[1]
with open("tmp/codes-pos.txt","a") as f:
    for x in s.split(";"):
        x=x.strip()
        if x: f.write(x+"\n")
