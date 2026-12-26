import re,sys,os
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/010-lawn-mowing-simulator/_work/pages/'
for f in sorted(os.listdir(base)):
    m=re.match(r'store-steampowered-com-app-(\d+)',f)
    if not m: continue
    t=open(base+f,encoding='utf-8',errors='replace').read()
    hits=re.findall(r'(\d{1,3})% of the ([\d,]+) user reviews[^.]{0,80}',t)
    h2=re.findall(r'([\d,]+) (?:user )?reviews? (?:in your language|English)|English Reviews[^\n]{0,80}',t)
    price=re.findall(r'\$\d+\.\d\d',t)[:4]
    print(m.group(1), hits[:3], price)
