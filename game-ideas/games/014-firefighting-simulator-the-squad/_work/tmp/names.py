import glob,json,re
B='D:/Omar Games/games/014-firefighting-simulator-the-squad/_work/'
texts={}
for f in glob.glob(B+'pages/*.txt')+glob.glob(B+'steam/*.md'):
    texts[f.split('\\')[-1].split('/')[-1][:40]]=open(f,encoding='utf-8').read().lower()
for l in open(B+'reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): texts[r['n']]=(r['text']+' '+str(r.get('developer_answer') or '')).lower()
names=['Baptism of Fire','Home Crafting','Smoke At The Bungalow','Bricks Don','Two Stories Troubles','Ladder And Elevation','Batter Down The Hatches','Unstable Rooftop','Through the Roof','Inflaming Of A Dumpster','Container and Pal','Burning News','Hot Headline','Explosive Hot Dogs','Hot Food Truck Parking','Behind The Fast Food','Wildfire Park','Bike, Hike','The Office Burn-Out','Office Moving Day','Flaming Hot Breakfast','Drive-In','The Red-Hot Party','The Sound of Flames','Go Through Fire And Water','Explosive Load','Industrial Maze Ablaze','Outback Warehouse','The Night Shift Of Flames',"Hell's Shelves",'Storage Mayhem','Subway Renovation','Failed Testflight','Precau']
for n in names:
    hits=[k for k,v in texts.items() if n.lower() in v]
    print(n,'->',len(hits),hits[:4])
