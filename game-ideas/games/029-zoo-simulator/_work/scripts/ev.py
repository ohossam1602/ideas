import json,sys,re,time
sys.stdout.reconfigure(encoding='utf-8')
s=open(sys.argv[1],encoding='utf-8').read()
i=s.find('{'); 
d=json.loads(s[i:])
for e in d['events']:
    b=e.get('announcement_body') or {}
    body=b.get('body') or ''
    t=time.strftime('%Y-%m-%d',time.gmtime(b.get('posttime') or 0))
    pics=re.findall(r'\{STEAM_CLAN_IMAGE\}/([0-9]+/[0-9a-f]+\.\w+)',body)
    pics+=re.findall(r'https://clan\.\w+\.steamstatic\.com/images/+([0-9]+/[0-9a-f]+\.\w+)',body)
    yt=re.findall(r'previewyoutube="?([\w-]+)',body)
    if sys.argv[2]=='pics':
        print(f"## {t} {b.get('headline')} gid={b.get('gid')}")
        for p in pics: print('   ',p)
        if yt: print('    youtube',yt)
    elif sys.argv[2] in (b.get('headline') or ''):
        print(t,b.get('headline')); print(body)
