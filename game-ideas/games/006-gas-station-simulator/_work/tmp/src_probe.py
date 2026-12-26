import io,re,glob,json,urllib.parse,datetime
rows=[l for l in io.open('tmp/sources.txt',encoding='utf-8').read().splitlines() if l.startswith('| http')]
urls=[r.split(' | ')[0][2:] for r in rows]
m={}
for f in glob.glob('pages/*.txt'):
    s=io.open(f,encoding='utf-8').read()
    a=re.match(r'ADDRESS: (\S+)',s)
    if a: m[a.group(1)]=s
miss=[u for u in urls if u not in m]
print('rows',len(urls),'with saved text',len(urls)-len(miss))
for u in urls:
    s=m.get(u,'')
    if 'appdetails' in u:
        a=re.search(r'appids=(\d+)',u).group(1); n=re.search(r'"name": "([^"]+)"',s)
        print('AD',a,n.group(1) if n else '?','filters=' + (re.search(r'filters=([^&]+)',u).group(1) if 'filters=' in u else ''))
    elif 'ajaxgetpartnerevents' in u:
        o=re.search(r'offset=(\d+)',u).group(1); c=re.search(r'count=(\d+)',u).group(1)
        n=re.search(r'"event_name": "((?:[^"\\]|\\.)*)"',s); t=re.search(r'"rtime32_start_time": (\d+)',s)
        print('EV',o,c,datetime.datetime.utcfromtimestamp(int(t.group(1))).date() if t else '?',n.group(1)[:80] if n else '?')
    elif 'api.steampowered' in u:
        q=urllib.parse.unquote(u.split('input_json=')[1].split('&')[0]) if 'input_json=' in u else ''
        print('RV',q[:200])
    elif 'gpw.pl' in u or 'newconnect' in u:
        t=urllib.parse.unquote(u.split('title=')[1], errors='replace')
        d=re.search(r'(20\d\d-\d\d-\d\d|\d\d-\d\d-20\d\d)',s)
        print('PL',re.search(r'geru_id=(\d+)',u).group(1),d.group(1) if d else '?',t.replace('+',' ')[:150])
    else:
        print('OT',u[:110])
