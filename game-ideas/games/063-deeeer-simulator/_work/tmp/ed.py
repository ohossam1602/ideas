import sys,io
path,spec=sys.argv[1],sys.argv[2]
ns={}
exec(open(spec,encoding='utf-8').read(),ns)
s=open(path,encoding='utf-8',newline='').read()
crlf='\r\n' in s
if crlf: s=s.replace('\r\n','\n')
bad=[]
for old,new in ns['E']:
    c=s.count(old)
    if c!=1: bad.append((c,old[:90])); continue
    s=s.replace(old,new)
if bad:
    print('NOT APPLIED, nothing written:',bad); sys.exit(1)
if crlf: s=s.replace('\n','\r\n')
open(path,'w',encoding='utf-8',newline='').write(s)
print('ok',len(ns['E']),'edits in',path)
