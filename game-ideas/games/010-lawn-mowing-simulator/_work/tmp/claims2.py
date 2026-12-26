import re,sys,os
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/010-lawn-mowing-simulator/_work/pages/'
files=os.listdir(base)
checks=[
 ('waytoomany-games',[r'\b31\b']),
 ('pcinvasion-com',[r'\b31\b',r'five (contracts|jobs|offers)|5 (contracts|jobs|offers)']),
 ('gamepitt-co-uk',[r'95 ?%',r'May 2022|24(th)? May']),
 ('thesixthaxis-com-p-384720',[r'2,500',r'4,375',r'quite a grind',r'monotonous']),
 ('completexbox',[r'20,000',r'35,000',r'Moderna',r'unlimited|no limit']),
 ('primagames-com-gaming-lawn-mowing-simulator-how-to-grow',[r'50,000',r'75,000',r'7,500',r'highway robbery',r'without losing much',r'100,000']),
 ('primagames-com-gaming-lawn-mowing-simulator-beginners',[r'first person',r'top.?down|bird|overhead|above',r'20 (pounds|£)|£ ?20',r'can be a pain']),
 ('ztgd-com',[r'overly simple',r'560',r'eight pounds|£ ?8']),
 ('geeksundergrace',[r'valuable',r'educational']),
 ('fingerguns-net-reviews-2021',[r'small text|text is (very )?small|tiny']),
 ('thegamehoard',[r'thin']),
 ('3rd-strike-com-144900',[r'.']),
 ('3rd-strike-com-164706',[r'massive visual downgrade',r'generic|rock']),
 ('duuro-net',[r'completely',r'avoid']),
 ('mcvuk-com-business-news-lawn-mowing-simulator',[r'snagging|hard|soften|fail']),
]
for pref,pats in checks:
    fs=[f for f in files if f.startswith(pref)]
    if not fs: print(pref,'NOFILE'); continue
    t=open(base+fs[0],encoding='utf-8',errors='replace').read()
    res=[]
    for p in pats:
        m=re.search(p,t,re.I)
        res.append(f'{p}={"Y:"+t[max(0,m.start()-40):m.end()+40].replace(chr(10)," ") if m else "NO"}')
    print(pref[:30],' || '.join(res))
