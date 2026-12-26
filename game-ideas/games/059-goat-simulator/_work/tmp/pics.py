import json, os, re, struct, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
def size(p):
    with open(p,'rb') as f:
        d=f.read()
    i=2
    while i<len(d)-9:
        if d[i]!=0xFF: i+=1; continue
        m=d[i+1]
        if m in (0xC0,0xC1,0xC2,0xC3):
            h,w=struct.unpack('>HH',d[i+5:i+9]); return w,h
        if m in (0xD8,0x01) or 0xD0<=m<=0xD9: i+=2; continue
        L=struct.unpack('>H',d[i+2:i+4])[0]; i+=2+L
    return (0,0)
idx={}
for line in open('images/index.md',encoding='utf-8'):
    m=re.match(r'\|\s*(\S+\.jpg)\s*\|\s*(\w+)',line)
    if m: idx[m.group(1)]=m.group(2)
out=[]
for f in sorted(os.listdir('images')):
    if f.endswith('.jpg'):
        w,h=size('images/'+f); out.append('%s %dx%d' % (f.replace('.jpg',''), w, h))
print(' | '.join(out))
c=json.load(open('_work/cand.json',encoding='utf-8'))
want=['c328','c329','c334','c351','c357','c363','c364','c365','c367','c369','c370','c375','c377','c379','c380','c381','c384','c385','c386']
items = c.items() if isinstance(c, dict) else [(x.get('id') or x.get('n'), x) for x in c]
keys=list(c.keys())[:5] if isinstance(c, dict) else []
print('cand.json type:', type(c).__name__, keys)
