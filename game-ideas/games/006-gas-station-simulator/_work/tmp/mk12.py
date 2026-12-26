import io,re,glob,json,urllib.parse,datetime
rows=[l for l in io.open('tmp/sources.txt',encoding='utf-8').read().splitlines() if l.startswith('| http')]
rows=[[c.strip() for c in r.strip('|').split('|')] for r in rows]
txt={}
for f in glob.glob('pages/*.txt'):
    s=io.open(f,encoding='utf-8').read()
    a=re.match(r'ADDRESS: (\S+)',s)
    if a: txt[a.group(1)]=s
names={}
for u,s in txt.items():
    if 'appdetails' in u:
        a=re.search(r'appids=(\d+)',u).group(1); n=re.search(r'"name": "([^"]+)"',s)
        if n: names[a]=n.group(1)
PL={'184200':'ESPI 17/2021 (2021-07-20): wishlist over 100,000, prologue over 250,000 downloads',
'184702':'ESPI 18/2021 (2021-08-09): console ports agreed with MD Games; prologue about 280,000 downloads',
'185871':'ESPI 23/2021 (2021-09-15): production cost (about 450,000 PLN) paid back 1.5 hours after release',
'185938':'ESPI 24/2021 (2021-09-18): about 71,000 sold in 72 hours, Steam top seller',
'185945':'ESPI 25/2021 (2021-09-20): 105,000 sold, peak players, refunds, buyer countries',
'186115':'ESPI 26/2021 (2021-09-27): about 200,000 sold',
'186571':'ESPI 29/2021 (2021-10-11): over 250,000 sold',
'186825':'ESPI 33/2021 (2021-10-19): about 300,000 sold',
'189793':'ESPI 35/2021 (2021-11-03): Nintendo Switch port agreement',
'192362':'ESPI 40/2022 (2022-01-13): GOG release set for 2022-01-24, free car wash for 2022-01-27',
'193261':'ESPI 41/2022 (2022-02-08): macOS port announced; over 450,000 sold by end of 2021',
'194884':'ESPI 7/2022 (2022-03-28): date of the first paid add-on and roadmap',
'195956':'ESPI 9/2022 (2022-05-09): first paid add-on moved to 2022-05-18',
'200101':'EBI 16/2022 (2022-08-02): game joins Humble Choice',
'201147':'ESPI 19/2022 (2022-09-07): Humble Choice result (US$150,000 one-off)',
'201350':'ESPI 23/2022 (2022-09-17): main update released',
'202086':'ESPI 31/2022 (2022-10-23): over 13,000 console sales in 72 hours',
'203821':'ESPI 37/2022 (2022-12-22): 1 million sold (with consoles and paid add-ons)',
'435198':'ESPI 5/2024 (2024-02-08): contract with Duality S.A. for the Shady Deals add-on',
'436780':'ESPI 9/2024 (2024-03-14): development plan for 2024',
'437841':'ESPI 10/2024 (2024-04-02): Tidal Wave add-on cost paid back, first week sales and review share',
'439024':'ESPI 12/2024 (2024-04-22): Steam income over US$10 million by 2024-03-20, so Steam cut fell from 30% to 25%',
'447171':'ESPI 17/2024 (2024-07-11): Car Junkyard date and price; three paid add-ons about 370,000 sold',
'454998':'ESPI 20/2024 (2024-11-05): Car Junkyard cost paid back in under 7 weeks',
'467343':'ESPI 21/2025 (2025-05-29): Shady Deals contract ended',
'467901':'ESPI 24/2025 (2025-06-04): publishing agreement with Shochiku for the game and add-ons',
'475649':'ESPI 35/2025 (2025-10-22): shareholder selling shares (no game fact used)',
'476695':'ESPI 39/2025 (2025-11-12): answers to a shareholder (no game fact used)',
'478258':'ESPI 41/2025 (2025-12-08): Japanese relaunch date; earlier Japan sales about 7,500',
'481145':'ESPI 3/2026 (2026-01-30): new Shochiku agreement for China and nearby markets',
'481228':'ESPI 4/2026 (2026-02-02): Car Junkyard date on consoles',
'496561':'ESPI 20/2026 (2026-09-07): RV Camp date on PS5 and Xbox Series X',
'497459':'ESPI 22/2026 (2026-09-23): RV Camp date on PS4 and Xbox One',
'498695':'ESPI 25/2026 (2026-10-12): Road Diner Simulator full release date',
'502097':'ESPI 26/2026 (2026-12-08): free Bikers add-on date (21 January 2027)'}
OT=[('wikipedia.org','No article for the game (page not found)'),
('techraptor','Beginner guide: first steps, uncle\'s calls, tips; three screenshots'),
('employee-management','Developer article (ModDB, 2021): employees, pay, rest; two pre-release screenshots'),
('supply-management','Developer article (ModDB, 2021): supplies, decorations, computer; five pre-release screenshots'),
('opencritic.com/game/12003/gas-station-simulator/reviews','Critic review list and scores'),
('opencritic','Average 73, 91% of 11 critics recommend'),
('metacritic','Refused to programs; only the 72 score shown by the Steam store is used'),
('destructoid','Press review 7.5: goal, about 13 hours, mini-games; three screenshots'),
('gamesradar','Feature on playing it: stress, odd characters, shop goods'),
('screenrant','Press review 3.5/5: story, satisfaction, bugs; one screenshot'),
('gamingtrend','Page not found'),
('gamespew','Press review 7/10 (PS4): janky but absorbing, console notes'),
('cubed3','Press review 7/10 (Switch): lag, jitter, humour; two screenshots'),
('heypoorplayer','Press review 3/5: about 20 hours plus 20 for achievements, staff faults; six screenshots'),
('moviesgamesandtech','Press review 8/10 (Xbox): radial menu, country audio, accents, price; one screenshot'),
('ladiesgamers','Press review "Liked a lot": US$17.99, about 15 hours; six screenshots'),
('steamcommunity.com/app/1149620/guides','List of player guides'),
('2619309799','Player guide: products, minimum orders, prices, shelf capacities'),
('3290233359','Player guide: how to unlock the achievements (including hidden ones)'),
('pcgamingwiki','Engine, settings, sliders, save folder, DirectX'),
('mobygames','Refused to programs (credits missing)'),
('apps.microsoft','Windows/Xbox store page'),
('gamespress.com/Streamer','Press release (2021-08-11): PC date, console plan, trailer'),
('gamespress.com/One-Week','Press release on Roadhouse Simulator (2026)'),
('gamedeveloper.com','Press release page on the console launch'),
('gamepressure.com/games/','Store-like summary and platform dates'),
('giantbomb','Refused to programs'),
('savingcontent.com/2021/09/24','Page not found'),
('savingcontent','Press review 4/5: load time, Dennis option, closing sign; two screenshots'),
('playstation.com','PlayStation store page'),
('xbox.com','Xbox store page: price, rating (Teen), languages'),
('nintendo.com','Switch store page: rating, compatibility'),
('nindiespotlight','Switch review 7.9'),
('gamingprofessors','Refused to programs'),
('gasstationsimulatorthegame','Official site: feature summary'),
('drago-entertainment.com/about','Studio: almost 50 developers, founded 1998, managers'),
('drago-entertainment.com/news','Studio news list'),
('ir.drago-entertainment.com/raporty','Company report list'),
('ir.drago-entertainment.com/page/','Company news list'),
('car-junkyard-dlc','Company post: Car Junkyard cost recovered'),
('2024-roku','Company post: plans for 2024'),
('prequel-do','Company post: Roadhouse Simulator prequel, almost 2 million copies'),
('rv-camp-dlc-juz','Company post: RV Camp released'),
('ir.drago-entertainment.com','Company investor site front page'),
('drago-entertainment.com','Studio home page'),
('howlongtobeat','Refused (robots); playtimes taken from the DekuDeals page'),
('epicgames','Refused to programs'),
('wemod','Full list of 100 achievements with texts and percentages'),
('tvtropes','Story, characters, mechanics notes'),
('discord','Official server page: review and community numbers'),
('gamepressure.com/game-company','Studio\'s other games and dates'),
('dekudeals','Playtime figures, ratings, console dates, file size'),
('gamegeeker','Refused'),
('vulgarknight','Player tips: fastest money, UFO button, repairs')]
def desc(u):
    if 'gpw.pl' in u or 'newconnect' in u:
        return PL[re.search(r'geru_id=(\d+)',u).group(1)]
    if 'appdetails' in u:
        a=re.search(r'appids=(\d+)',u).group(1)
        return 'Store facts for %s: release date, US price, developer, features, description' % names.get(a,a)
    if 'ajaxgetpartnerevents' in u:
        s=txt.get(u,'')
        n=re.search(r'"event_name": "((?:[^"\\]|\\.)*)"',s); t=re.search(r'"rtime32_start_time": (\d+)',s)
        nm=json.loads('"'+n.group(1)+'"') if n else '?'
        d=datetime.datetime.fromtimestamp(int(t.group(1)),datetime.timezone.utc).date() if t else '?'
        return 'Developer news post %s: %s' % (d,nm.replace('|','/'))
    if 'api.steampowered' in u:
        q=json.loads(urllib.parse.unquote(u.split('input_json=')[1].split('&')[0]))
        nm=names.get(str(q['appid']),str(q['appid']))
        if q.get('num_per_page')==1: return 'Review totals (all languages) for %s' % nm
        if q.get('num_per_page')==5: return 'Sample review request for %s' % nm
        k={1:'positive',2:'negative',0:'all'}[q['review_type']]
        return 'Most helpful %s English reviews of %s' % (k,nm)
    if '/appreviews/' in u: return 'Reviews of Pumping Simulator 2'
    if 'storesearch' in u:
        return 'Store search for the app id: %s' % urllib.parse.unquote(u.split('term=')[1].split('&')[0])
    m=re.match(r'https://store.steampowered.com/app/(\d+)/$',u)
    if m: return 'Add-on store page of %s: description, review score, screenshots' % names.get(m.group(1),m.group(1))
    for k,v in OT:
        if k in u: return v
    raise KeyError(u)
grp={'A':[], 'B':[], 'C':[], 'D':[], 'E':[], 'F':[], 'G':[], 'H':[]}
for u,d,st in rows:
    add=desc(u)
    line='| %s | %s | %s |' % (u,d,add)
    if st!='OK': grp['H'].append('| %s | %s | %s: %s |' % (u,d,st.capitalize(),add)); continue
    if 'ajaxgetpartnerevents' in u: grp['B'].append(line)
    elif ('gpw.pl' in u or 'newconnect' in u or 'drago-entertainment' in u): grp['E'].append(line)
    elif any(k in u for k in ('2670630','613100','1290000','1190000','991170','1388870','671970','914010','3565480','1160920','3690030','2709570','3044440','2499470','516750','1747470','storesearch')): grp['D'].append(line)
    elif re.search(r'(2137370|1940030|2126170|2600880|2782920|3014630|3543920|5610410)',u): grp['C'].append(line)
    elif any(k in u for k in ('destructoid','gamesradar','screenrant','gamespew','cubed3','heypoorplayer','moviesgames','ladiesgamers','savingcontent','opencritic','gamespress','gamedeveloper','nindie','techraptor','moddb','vulgarknight')): grp['F'].append(line)
    else: grp['G'].append(line)
head='| Address | Read on | What came from it |\n|---|---|---|\n'
out=['# Gas Station Simulator: sources','',
'Everything was fetched with the shared tool on 2026-12-25. Metacritic (72) and the long playtime figures are second-hand, as said below.','',
'## 1. The game on Steam (collected for the manual by the tool before the work began)','',head+'\n'.join([
'| https://store.steampowered.com/app/1149620/ | 2026-12-25 | Store facts (developers, publishers, date, price, platforms, languages, requirements), monthly review history, store screenshots |',
'| https://store.steampowered.com/news/app/1149620/ | 2026-12-25 | 356 developer posts: patch notes, add-ons, diaries |',
'| https://steamcommunity.com/achievements/1149620 | 2026-12-25 | 101 achievement names and percentages |',
'| https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ | 2026-12-25 | 1,997 player reviews (998 negative, 999 positive with text) from ten periods, all languages; totals 24,507 positive, 3,381 negative |'
]),'']
for k,title in (('B','2. Developer posts read in full'),('C','3. Add-ons'),('D','4. Similar games'),('E','5. The company: reports and site'),('F','6. Press, developer articles and player tips'),('G','7. Databases, guides and community')):
    out+=['## '+title,'',head+'\n'.join(grp[k]),'']
pics=[
'3442287437','3422295006','3441192141','3400192052','3720957826','3480918095','3833186333','3476925670','3679728644','3471442413','3402182525']
import collections
c=json.load(io.open('cand.json',encoding='utf-8'))
items=c if isinstance(c,list) else c.get('cand') or c.get('items') or list(c.values())
pg=collections.OrderedDict()
for i in items:
    if i.get('kept') and 'steamcommunity.com/sharedfiles' in i.get('page',''):
        pg.setdefault(i['page'],[]).append(i['kept'][:3])
out+=['## 8. Player screenshot pages used for pictures','',head+'\n'.join('| %s | 2026-12-25 | Player screenshot, picture %s |' % (p,', '.join(n)) for p,n in pg.items()),'',
'Every picture\'s own source page is also in `images/index.md`.','',
'## 9. Refused or missing, and what that leaves out','',head+'\n'.join(grp['H']),'',
'- **Metacritic, MobyGames, GiantBomb:** full critic list, user score and credits (composer, team) could not be read.',
'- **HowLongToBeat:** playtimes (12.5 h main, 17 h with extras, 29.5 h all) are as quoted by DekuDeals.',
'- **GamingTrend, one Saving Content page, Wikipedia:** not there; GamingTrend\'s 80 is as listed by OpenCritic.',
'- **Epic Games Store, two review sites (gamingprofessors.cz, gamegeeker):** nothing used.',
'- **steamcommunity.com:** only two guides were read, by the rules; forum threads were not.','']
io.open('../12-sources.md','w',encoding='utf-8',newline='\n').write('\n'.join(out))
print({k:len(v) for k,v in grp.items()})
