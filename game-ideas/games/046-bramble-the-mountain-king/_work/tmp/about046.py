import glob,re,sys
sys.stdout.reconfigure(encoding='utf-8')
want=sys.argv[1:]
for f in sorted(glob.glob('pages/store-steampowered-com-app-*.txt')):
    m=re.search(r'app-(\d+)-',f); app=m.group(1)
    if app not in want: continue
    t=open(f,encoding='utf-8').read()
    i=t.find('About This Game')
    body=t[i+len('About This Game'):i+1500] if i>=0 else t[:900]
    body=re.sub(r'\n{2,}','\n',body).strip()
    price=re.findall(r'\$\d+\.\d\d',t)[:3]
    print(f"== {app} price_seen {price}\n{body[:850]}")
