import re,glob,collections
addr=set()
for f in glob.glob('_work/pages/*'):
    try:
        with open(f,encoding='utf-8',errors='ignore') as h:
            first=h.readline()
    except Exception: continue
    if first.startswith('ADDRESS:'): addr.add(first.split(':',1)[1].strip().rstrip('/'))
others=''
for f in glob.glob('_work/steam/*')+glob.glob('_work/*.md')+glob.glob('_work/**/index*',recursive=True)+glob.glob('images/index.md'):
    try: others+=open(f,encoding='utf-8',errors='ignore').read()
    except Exception: pass
src=open('12-sources.md',encoding='utf-8').read()
urls=re.findall(r"https?://[^\s|]+",src)
urls=[u.rstrip('.,;').rstrip('/') for u in urls]
c=collections.Counter(urls)
dups={u:n for u,n in c.items() if n>1}
missing=[u for u in c if u not in addr and u not in others]
print('urls',len(urls),'unique',len(c),'saved pages',len(addr))
print('dups',dups)
print('not found in saved pages or other work files:',len(missing))
for u in missing[:60]: print('  ',u)

# which section lists each missing address
sec={}; cur=''
for line in src.split('\n'):
    if line.startswith('## '): cur=line
    for u in re.findall(r"https?://[^\s|]+",line):
        sec.setdefault(u.rstrip('.,;').rstrip('/'),cur)
by=collections.defaultdict(list)
for u in missing: by[sec.get(u,'?')].append(u)
for s,l in by.items():
    print('##',s,len(l))
    for u in l[:6]: print('     ',u)
