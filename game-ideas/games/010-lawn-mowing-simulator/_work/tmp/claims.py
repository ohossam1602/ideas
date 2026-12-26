import re,sys
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/010-lawn-mowing-simulator/_work/pages/'
import os
files=os.listdir(base)
def find(prefix):
    return [f for f in files if f.startswith(prefix)]
checks=[
 ('mcvuk-com-business-news-lawn-mowing-simulator',[r'Harper',r'Greenwell',r'2014',r'January 2020|Jan 2020',r'year',r'time.?limit|fail']),
 ('thebusinessdesk-com',[r'team of 20',r'June 2021|23 June|June 23']),
 ('nme-com',[r'Payne',r'Davies',r'Harper',r'chocolate.?box']),
 ('pcgamingwiki-com',[r'Unity']),
 ('playtracker-net',[r'Unity']),
 ('gamespress-com-lawn-mowing-simulator-launches-on-playstation',[r'31(st)? March|March 31',r'3 million']),
 ('gamespress-com-here-we-mow',[r'3 million|three million',r'September 23|23 September']),
 ('rapidreviewsuk-com',[r'21(st)? March|March 21',r'PEGI',r'2 ?/ ?5']),
 ('apptrigger-com',[r'14(th)? March|March 14']),
 ('microsoft-com',[r'IARC|3\+|PEGI']),
 ('xbox-com-mt-mt',[r'IARC|3\+|PEGI']),
 ('steamspy-com',[r'100,000|200,000|Owners',r'3:16|1:51|03:16|01:51']),
 ('news-xbox-com-en-us-2021-12-02',[r'Game Pass',r'December 2']),
 ('news-xbox-com-en-us-2023-05-16',[r'May 31']),
 ('80-lv-partners',[r'2014',r'Train Sim']),
]
for pref,pats in checks:
    fs=find(pref)
    if not fs: print(pref,'NOFILE'); continue
    t=open(base+fs[0],encoding='utf-8',errors='replace').read()
    res=[]
    for p in pats:
        m=re.search(p,t,re.I)
        res.append(f'{p}={"Y:"+t[max(0,m.start()-30):m.end()+30].replace(chr(10)," ") if m else "NO"}')
    print(pref[:40],' || '.join(res))
