import re,sys,subprocess,glob
f=sys.argv[1]; cap=int(sys.argv[2])
src=open(glob.glob(f+'-*.md')[0]).read()
def rev(i):
    o=subprocess.run(['/usr/bin/python3','-I','_work/tmp/r2.py',f'{i}:0:{cap}'],capture_output=True,text=True).stdout
    return re.sub(r'\s+',' ',o)[:cap+120]
seen=set()
units=[]
for line in src.split('\n'):
    if line.startswith('|'): units.append(line); continue
    units+=re.split(r'(?<=[.!?])\s+(?=[A-Z"“*(])',line)
for u in units:
    ids=re.findall(r'\b[NP]\d{1,4}\b',u)
    if not ids: continue
    print('\n### '+u.strip())
    for i in dict.fromkeys(ids):
        if i in seen: print('  =',i); continue
        seen.add(i); print('  ',rev(i))
