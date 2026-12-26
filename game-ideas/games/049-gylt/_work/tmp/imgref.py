import re,glob,os
have=set(os.listdir('images'))
nums={f[:3] for f in have if f[:3].isdigit()}
for f in sorted(glob.glob('*.md'))+['images/index.md']:
    t=open(f,encoding='utf-8').read()
    for m in re.finditer(r'images/([0-9]{3}[A-Za-z0-9._-]*\.(?:jpg|png|jpeg|webp))',t):
        if m.group(1) not in have: print(f,'missing file',m.group(1))
    for m in re.finditer(r'`([0-9]{3}[A-Za-z0-9._-]*\.(?:jpg|png|jpeg|webp))`',t):
        if m.group(1) not in have: print(f,'missing file',m.group(1))
    for m in re.finditer(r'`(\d{3})`',t):
        if m.group(1) not in nums: print(f,'missing number',m.group(1))
print('pictures',len(nums))
