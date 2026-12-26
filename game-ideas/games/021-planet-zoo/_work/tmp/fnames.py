import os,re,sys
base=sys.argv[1]
names={f[:3]:f for f in os.listdir(os.path.join(base,'images')) if f.endswith('.jpg')}
p=os.path.join(base,sys.argv[2])
t=open(p,encoding='utf-8').read()
n=0
def rep(m):
    global n
    num=m.group(0)
    if num in names:
        n+=1
        return '`'+names[num]+'`'
    return num
t=re.sub(r'(?<=\()\d{3}(?=[,)])|(?<=, )\d{3}(?=[,)]| \|)|(?<=\| )\d{3}(?=[,]| \|)',rep,t)
t=t.replace('Picture numbers mean files in `images/` (number at the start of the file name).','File names mean files in `images/`.')
open(p,'w',encoding='utf-8',newline='\n').write(t)
print(n,'replaced')
left=[m for m in re.findall(r'(?<![\d,.#`-])\d{3}(?![\d,.%a-z])',t)]
print('left 3-digit tokens:',left)
