import glob, re, sys
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/047-somerville/'
s12=open(base+'12-sources.md',encoding='utf-8').read()
def key(u):
    u=u.strip().rstrip('/').lower()
    u=re.sub(r'^https?://(www\.)?','',u)
    return u
listed=s12.lower()
miss=[]
for f in sorted(glob.glob(base+'_work/pages/*.txt')):
    first=open(f,encoding='utf-8').readline()
    m=re.match(r'ADDRESS:\s*(\S+)',first)
    if not m: continue
    k=key(m.group(1))
    if k not in listed.replace('https://','').replace('http://','').replace('www.',''):
        miss.append(m.group(1))
print(len(miss))
for u in miss: print(u)
