src=open('_work/tmp/rp_edit1.py',encoding='utf-8').read().split('# ---- 00')[0]; exec(src)
import re,json
sys.path.insert(0,'_work/tmp')
from rp_tags import T
from rp_words import W
f='09-what-players-disliked.md'
rep(f,"the lost secret units in January, March and August 2025 and 2026 (N749, N781, N972).","the lost secret units in early 2025 (N749, N781) and August 2026 (N972).")
rep(f,"(20 reviews, such as","(20 reviews of these two years, such as")
rep(f,"| Units that look different and act alike | 6 of 1,000 (N144, N218, N423, N551, N679, N945) |","| Units that look different and act alike | 5 of 1,000 (N144, N218, N551, N679, N945) |")
# tables for 12
name={'09-3':'Crashes, freezes, no start','09-5':'Workshop, mods, own-content pages fail','09-6':'Own work, found units or saves lost or shut','09-7':'Luck and unfair levels','09-8':'Playing online is thin','09-8m':'Playing online missed before April 2021','09-9':'Strength out of balance','09-10':'Better to watch than to play','09-11':'No orders, soldiers without sense','09-12':'Left alone, no more updates','09-13':'Camera, controls, menus','09-14':'Old free version was better, or shown things missing','09-15':'Creators too narrow or faulty','09-16':'Nothing explained','09-17':'Hunting secrets','09-18':'Achievements','09-19':'No feeling of getting further','09-20':'Hard on eyes and stomach'}
R={int(r['n'][1:]):' '.join(r['text'].split()) for r in map(json.loads,open('_work/reviews/raw.jsonl')) if r['n'][:1]=='N'}
P=[(r['n'],' '.join(r['text'].split())) for r in map(json.loads,open('_work/reviews/raw.jsonl')) if r['n'][:1]=='P']
L={}
rows='';words=''
for k,v in T.items():
    c=re.search(r'\((09-\d+)\)',k)[1]; kk=c+('m' if 'missed' in k else '')
    L[f'{name[kk]} ({c})']=v
    h=sum(1 for t in R.values() if re.search(W[c],t,re.I))
    rows+=f"| {name[kk]} ({c}) | {h} | {len(v)} | {', '.join(map(str,v))} |\n"
for k,rx in W.items():
    h=sum(1 for t in R.values() if re.search(rx,t,re.I))
    words+=f"{k} [bad reviews]: {h} hits\n    {rx}\n"
fam=r"no blood|bloodless|family|\bson\b|my kid|\bkids?\b|children|\bdad\b|血腥|老少|孩子|弟|小孩|кровав|дет(ям|и|ей)\b"
slow=r"slow.?mo|slomo|замедл|слоу|慢动作|慢放|子弹时间|c[âa]mera lenta|ralenti|zeitlupe|스로|スロー"
fh={n for n,t in P if re.search(fam,t,re.I)}; sh={n for n,t in P if re.search(slow,t,re.I)}
FL='P155 P333 P398 P448 P456 P466 P600 P649 P665 P705 P932 P968'.split(); SL='P41 P44 P51 P57 P82 P611'.split()
print('missing',set(FL)-fh,set(SL)-sh,len(fh),len(sh))
eula=r"agreement|eula|用户协议"; print('eula',[n for n,t in R.items() if re.search(eula,t,re.I)])
words+=f"08-14 family [good reviews]: {len(fh)} hits, 12 mean it (many are ready-made lists with a tick at Kids)\n    {fam}\n08-17 slow motion [good reviews]: {len(sh)} hits, 6 praise it\n    {slow}\n09-21 licence agreement [bad reviews]: N388, N656\n    {eula}\n09-21 the other four rows: noted while all bad reviews were read, no word list\n"
grows=f"| Good for children and family (08-14) | {len(fh)} | 12 | {', '.join(FL)} (good reviews) |\n| Slow motion praised (08-17) | {len(sh)} | 6 | {', '.join(SL)} (good reviews) |\n"
f='12-sources.md'; s=rd(f)
i=s.index('| Point | Count | Bad reviews (N) |'); j=s.index('Refunded (09-4):')
s=s[:i]+"The first count of these lists was too low (found by the check of 30 December 2026). So all 999 numbered bad reviews were read whole again on that day and each was put to every point it raises, also in passing. Then a word list was made for each point that finds every counted review; its other hits were looked at once more. \"Hits\" is what the list below finds, \"Count\" what means the point.\n\n| Point | Hits | Count | Bad reviews (N) |\n|---|---|---|---|\n"+rows+grows+"\n"+s[j:]
F[f]=s
rep(f,"  2. **By reading.** Hits of a list, and reviews noted while reading, were read one by one. Their numbers stand below.","  2. **By reading.** Every review was read whole and put to its points. The numbers, and the words with which the hits can be found again, stand below.")
rep(f,"## Seen only as search results, page not opened","""## Word lists of the counts by reading

Same rules as above, over the text with line breaks turned into spaces. The hits hold many reviews that mean something else; only the reviews in the table were counted.

```
"""+words+"""```

## Seen only as search results, page not opened""")
rep(f,"- Not found in the saved material: team size, age rating,","- Not found in the saved material: team size (one player believes about 13, N404), what the Twitch link does, which objects open Good and Evil, age rating,")
json.dump(L,open('_work/tmp/lists.json','w'))
for k,v in F.items(): open(k,'w',encoding='utf-8').write(v)
