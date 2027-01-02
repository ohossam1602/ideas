import sys,re,glob
# usage: pattern fileglob [n] [width]
args=sys.argv[1:]
i=0
while i<len(args):
    pat,gl=args[i],args[i+1]; n=int(args[i+2]); i+=3
    print('---',pat,'::',gl)
    for g in gl.split(','):
        for f in sorted(glob.glob('/home/user/gmwork/games/038-p-t-silent-hills/_work/pages/'+g)):
            t=open(f,encoding='utf-8',errors='replace').read()
            c=0;last=-999
            for m in re.finditer(pat,t,re.I):
                if m.start()-last<250: continue
                last=m.start();c+=1
                if c>n:break
                print('  *',t[max(0,m.start()-170):m.end()+230].replace('\n',' '))
