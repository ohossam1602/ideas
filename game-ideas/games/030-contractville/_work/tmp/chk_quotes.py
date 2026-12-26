import json,re,random,glob,os
R=[json.loads(l) for l in open(r'D:\Omar Games\games\030-contractville\_work\reviews\raw.jsonl',encoding='utf-8')]
def norm(s): return re.sub(r'\s+',' ',s.replace('\u2019',"'").replace('\u201c','"').replace('\u201d','"').lower())
N=[(r,norm(r['text'])) for r in R]
quotes=[]
for f in ['08-what-players-liked.md','09-what-players-disliked.md','03-progression-and-economy.md','05-story-and-characters.md','01-gameplay.md','06-sound-and-music.md','07-controls-and-interface.md','04-art-and-look.md']:
    t=open(r'D:\Omar Games\games\030-contractville\\'+f,encoding='utf-8').read()
    for m in re.finditer(r'"([^"\n]{20,260})"([^\n"]{0,120})',t):
        quotes.append((f,m.group(1),m.group(2)))
random.seed(5)
res=[]
for f,q,after in quotes:
    key=norm(q.split('[...]')[0]).strip(' .,!?')[:60]
    hit=[r for r,s in N if key in s]
    res.append((f,q,after,hit))
found=[x for x in res if x[3]]
print('quotes',len(quotes),'found',len(found))
for f,q,after,hit in random.sample(found,7):
    r=hit[0]
    print('---',f,'|',q[:110],'| AFTER:',after[:100])
    print('    ',r['n'],r['date'],r['kind'],r['hours_then'],'helpful',r['helpful'],r['language'],'|',r['text'][:300].replace(chr(10),' '))
# helpful-number check for all quotes that give "(N helpful" or "N agreed"
print('=== helpful/date mismatches')
for f,q,after,hit in found:
    m=re.search(r'(\d+) (?:helpful|agreed|found it helpful)',after)
    md=re.search(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (20\d\d)',after)
    mon={'Jan':'01','Feb':'02','Mar':'03','Apr':'04','May':'05','Jun':'06','Jul':'07','Aug':'08','Sep':'09','Oct':'10','Nov':'11','Dec':'12'}
    bad=[]
    if m and not any(abs(r['helpful']-int(m.group(1)))<=1 for r in hit): bad.append('helpful says %s real %s'%(m.group(1),[r['helpful'] for r in hit]))
    if md and not any(r['date'].startswith(md.group(2)+'-'+mon[md.group(1)]) for r in hit): bad.append('date says %s real %s'%(md.group(0),[r['date'] for r in hit]))
    if bad: print(f,'|',q[:80],'|',bad)
