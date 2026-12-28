import re,sys,subprocess
ids=sys.argv[2:]; pat=re.compile(sys.argv[1],re.I)
out=subprocess.run(['/usr/bin/python3','-I','r.py']+ids,capture_output=True,text=True).stdout
for l in out.split('\n\n'):
    for m in list(pat.finditer(l))[:2]:
        print(l[:8].strip(),'…',l[max(0,m.start()-300):m.end()+500].replace('\n',' ')); print()
