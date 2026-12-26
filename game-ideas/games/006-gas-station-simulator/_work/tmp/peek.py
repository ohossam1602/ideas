import io,re,glob
keys=['gasstationsimulatorthegame','gamegeeker','apps.microsoft','playstation.com','gamedeveloper.com','gamespress.com/Streamer','gamespress.com/One-Week','opencritic.com/game/12003/gas-station-simulator/reviews','steamcommunity.com/app/1149620/guides','store/products/gas-station-simulator-switch','xbox.com']
for f in glob.glob('pages/*.txt'):
    s=io.open(f,encoding='utf-8').read()
    a=re.match(r'ADDRESS: (\S+)',s)
    if not a: continue
    u=a.group(1)
    for k in keys:
        if k in u:
            body=re.sub(r'\s+',' ',s.split('\n',2)[2])
            i=body.lower().find('gas station')
            print('##',u[:80]); print(body[max(0,i-20):i+330] if i>=0 else body[:330])
