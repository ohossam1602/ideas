import json,re,sys,io,statistics as st,collections as c
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R='D:/Omar Games/games/001-supermarket-simulator/'
rv=[json.loads(l) for l in open(R+'_work/reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in rv if r['n'][0]=='N']; pos=[r for r in rv if r['n'][0]=='P']
print(len(neg),len(pos))
lang=c.Counter(r['language'] for r in rv); print(len(lang),lang.most_common())
print('langs pos',len(set(r['language'] for r in pos)),'neg',len(set(r['language'] for r in neg)))
hn=[float(r['hours_then'] or 0) for r in neg]; hp=[float(r['hours_then'] or 0) for r in pos]
print('median then neg',st.median(hn),'pos',st.median(hp))
print('neg <=2h',sum(h<=2 for h in hn),'<2',sum(h<2 for h in hn),'>30',sum(h>30 for h in hn),'>100',sum(h>100 for h in hn))
print('pos since 2025-10-08',sum(r['date']>='2025-10-08' for r in pos),'neg since',sum(r['date']>='2025-10-08' for r in neg))
print('neg with DLC',sum('dlc' in r['text'].lower() for r in neg))
print('neg Feb-Jun 2025',sum('2025-02-01'<=r['date']<='2025-06-18' for r in neg), sum('2025-02'<=r['date'][:7]<='2025-06' for r in neg))
kw=re.compile(r'stream|youtube|twitch|caseoh|game ?grumps|markiplier|kuplinov|auron|miniminter',re.I)
print('pos stream words',sum(bool(kw.search(r['text'])) for r in pos))
print('top helpful neg',sorted(((int(r['helpful']),r['n']) for r in neg),reverse=True)[:25])
print('top helpful pos',sorted(((int(r['helpful']),r['n']) for r in pos),reverse=True)[:8])
print('waiting/AFK/progress bar neg',sum(bool(re.search(r'waiting|\bafk\b|progress bar',r['text'],re.I)) for r in neg))
snd=re.compile(r'\bsounds?\b(?! like)|music|musik|música|musique|музык|звук|声音|音乐|音楽|音が|ses(?:ler)?\b|müzik',re.I)
print('sound words all',sum(bool(snd.search(r['text'])) for r in rv))
