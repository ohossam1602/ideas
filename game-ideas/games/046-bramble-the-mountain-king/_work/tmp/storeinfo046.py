import glob,re,sys
sys.stdout.reconfigure(encoding='utf-8')
skip={'424840'}
for f in sorted(glob.glob('pages/store-steampowered-com-app-*.txt')):
    if 'appreviews' in f: continue
    t=open(f,encoding='utf-8').read()
    m=re.search(r'app-(\d+)-',f); app=m.group(1)
    if app in ('1623940','2362250','2362270'): continue
    title=re.search(r'^# (.*)$',t,re.M); title=title.group(1) if title else '?'
    dev=re.search(r'\nDeveloper\n\n(.*?)\n',t); pub=re.search(r'\nPublisher\n\n(.*?)\n',t)
    rel=re.search(r'\nReleased\n\n(.*?)\n',t)
    desc=''
    if rel:
        rest=t[rel.end():].strip().split('\n\n')
        desc=rest[0][:330] if rest else ''
    rev=re.search(r'(All Reviews:\s*\n\n?.*?\n\n?.*?)\n',t)
    er=re.findall(r'English Reviews:?\s*\n?\n?\s*([A-Za-z ]+\([\d,]+\)[^\n]*)',t)
    allr=re.findall(r'((?:Overwhelmingly |Very |Mostly )?(?:Positive|Mixed|Negative)) \((\d+)% of ([\d,]+)\)',t)
    print(f"== {app} | {title}\n dev {dev.group(1) if dev else '?'} | pub {pub.group(1) if pub else '?'} | {rel.group(1) if rel else '?'}\n reviews {er[:1]} {allr[:2]}\n {desc}\n file {f.split('/')[-1] if '/' in f else f}")
