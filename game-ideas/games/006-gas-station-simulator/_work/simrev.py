import json, io, os, re, sys, hashlib, glob
from urllib.parse import quote
base = sys.argv[1]
apps = {2670630:'Supermarket Simulator',613100:'House Flipper',1290000:'PowerWash Simulator',1190000:'Car Mechanic Simulator 2021',2499470:'Pumping Simulator 2',991170:'Barn Finders',1388870:'Arcade Paradise',671970:'Junkyard Simulator',914010:'Train Station Renovation',3565480:'Roadhouse Simulator',1160920:'Food Truck Simulator',3690030:'The Last Gas Station',2709570:'Supermarket Together',3044440:'Gas Station Manager'}
out = io.open(os.path.join(base, 'similar_reviews.txt'), 'w', encoding='utf-8')
files = glob.glob(os.path.join(base, 'pages', '*getappreviews*'))
for a, n in apps.items():
    out.write(f"\n===== {n} ({a})\n")
    for t in (1, 2):
        b = {"appid": a, "filter": 0, "languages": ["english"], "day_range": 0, "review_type": t, "purchase_type": 1, "num_per_page": 25, "cursor": "*"}
        u = "https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/?input_json=" + quote(json.dumps(b, separators=(",", ":")), safe="")
        h = hashlib.sha1(u.encode()).hexdigest()
        f = [p for p in files if p.endswith(h[:5] + '.txt')]
        if not f:
            print('no file', a, n, t); continue
        s = io.open(f[0], encoding='utf-8').read()
        d = json.loads(s[s.find('{'):s.rfind('}')+1])['response']
        rs = d.get('reviews', [])
        print(n, t, len(rs))
        for r in rs:
            tx = re.sub(r'\s+', ' ', r['review'])
            tx = re.sub(r'\[/?[a-z0-9*=\"/:. _-]+\]', '', tx)
            out.write(f"{'POS' if t==1 else 'NEG'} {r['votes_up']} helpful, {r['author'].get('playtime_at_review',0)/60:.0f} h: {tx[:600]}\n")
out.close()
# remove the players' account numbers from all saved review pages
n = 0
for p in files:
    s = io.open(p, encoding='utf-8').read()
    s2 = re.sub(r'\n\s*"steamid": "\d+",', '', s)
    if s2 != s:
        io.open(p, 'w', encoding='utf-8').write(s2); n += 1
print('cleaned', n)
