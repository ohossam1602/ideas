import io,sys
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding="utf-8",errors="replace")
import re,sys
s=open('steam/news.md',encoding='utf-8').read()
parts=re.split(r'(?m)^(?=### \d{4}-\d{2}-\d{2})',s)
want=sys.argv[1:]
done=set()
for p in parts:
    m=re.match(r'### (\d{4}-\d{2}-\d{2})\s+(.*)',p)
    if m and m.group(1) in want and m.group(1) not in done:
        done.add(m.group(1))
        body=p[m.end():]
        body=re.sub(r'\{STEAM_CLAN_IMAGE\}\S+|https?://\S+|\[/?[a-z0-9=*_:"/\.\- ]+\]','',body,flags=re.I)
        body=re.sub(r'\n{2,}','\n',body).strip()
        print('###',m.group(1),m.group(2)[:80],'|',len(body)); print(body[:1500]); 
