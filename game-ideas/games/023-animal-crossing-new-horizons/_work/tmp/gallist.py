import re,sys,collections
rows=[]
for ln in open('gal.txt',encoding='utf-8',errors='replace'):
    m=re.match(r'\s*(\S+)\s+(.*?)\s+->\s+(https://dodo\.ac/\S+)',ln)
    if not m: continue
    w,cap,url=m.groups()
    name=url.rsplit('/',1)[1]
    rows.append((w,cap,name,url))
print('total',len(rows))
skip=re.compile(r'(_Icon|Icon\.|_Box_|Logo|Flag|_Sticker|Amiibo|amiibo|Card_|_Map_Icon|Inv_Icon|NH_Inv|Artwork_of|_NH_Model|_Model\.|Photo_Icon|_DIY_Icon)',re.I)
kept=[r for r in rows if not skip.search(r[2])]
print('after skip',len(kept))
# group by first token of name
pre=collections.Counter(re.split(r'[_\-]',r[2])[0] for r in kept)
print(pre.most_common(40))
if len(sys.argv)>1:
    a,b=int(sys.argv[1]),int(sys.argv[2])
    for r in kept[a:b]:
        print(r[0],'|',r[1][:70],'|',r[2][:90])
