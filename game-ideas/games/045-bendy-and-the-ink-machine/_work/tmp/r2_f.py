import re,sys,glob
pat=re.compile(sys.argv[1],re.I); files=sys.argv[2]; n=int(sys.argv[3]); w=int(sys.argv[4])
for f in sorted(glob.glob('../pages/'+files)):
    t=re.sub(r'\s+',' ',open(f,encoding='utf8',errors='replace').read()); k=0
    for m in pat.finditer(t):
        if k>=n: break
        print(f'[{f.split("/")[-1][:60]}] ...{t[max(0,m.start()-w):m.end()+w]}...'); k+=1
