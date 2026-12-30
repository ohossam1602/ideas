import sys,re,subprocess
# usage: ctx.py "P776:regex" ... prints 220 chars round each hit
for a in sys.argv[1:]:
    rid,rx=a.split(':',1)
    t=subprocess.run(['/usr/bin/python3','-I','_work/tmp/full.py',rid],capture_output=True,text=True).stdout
    hs=list(re.finditer(rx,t,re.I))
    print('##',rid,rx,len(hs))
    for m in hs[:4]:
        print('   …'+t[max(0,m.start()-200):m.end()+260].replace('\n',' ')+'…')
