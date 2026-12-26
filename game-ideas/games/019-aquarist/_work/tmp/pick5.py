import re,json,random,sys
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
d={str(r['n']):r for r in rows}
files=['00-overview','01-gameplay','02-content','03-progression-and-economy','04-art-and-look','05-story-and-characters','06-sound-and-music','07-controls-and-interface','08-what-players-liked','09-what-players-disliked']
cites={}
for f in files:
    for i,line in enumerate(open(f+'.md',encoding='utf-8'),1):
        for m in re.finditer(r'\b([PN]\d{1,4})\b',line):
            cites.setdefault(m.group(1),[]).append((f,i,line.strip()))
keys=sorted(cites)
random.seed(int(sys.argv[1]))
pick=random.sample(keys,int(sys.argv[2]))
print(len(keys),'distinct reviews cited; picked',pick)
for k in pick:
    r=d.get(k)
    print('=====',k, r['date'] if r else None, 'votes',r['helpful'] if r else None,'hours',r['hours_total'] if r else None,'lang',r['language'] if r else None)
    print('TEXT:', (r['text'][:1100] if r else 'NOT FOUND').replace('\n',' '))
    for f,i,l in cites[k][:3]:
        j=l.find(k)
        print('  CITED',f,i,'|',l[max(0,j-260):j+60])
