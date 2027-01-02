# checks: for every quote with a review number right behind it, does that review hold the quote? and do the vote numbers fit?
import json,re,glob,os
os.chdir('/home/user/gmwork/games/040-little-nightmares-ii')
rows={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
norm=lambda s: re.sub(r'[^a-z0-9]+','',s.lower())
ok=bad=0
for f in sorted(glob.glob('0*.md')+glob.glob('1*.md')):
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'"([^"]{6,})"[^"(]{0,40}\(([^)]*)\)',l):
            ids=re.findall(r'\b[NP]\d{1,3}\b',m.group(2))
            if not ids: continue
            q=norm(m.group(1))
            if 'translated' in m.group(2) or 'from' in m.group(2): print('  tr',f[:2],i,ids,m.group(1)[:60]); continue
            if any(q in norm(rows[x]['text']) for x in ids): ok+=1
            else: bad+=1; print('??',f[:2],i,ids,m.group(1)[:80])
        for m in re.finditer(r'\b([NP]\d{1,3})\b,[^();:]{0,45}?(\d+) (?:helpful )?votes',l):
            if rows[m.group(1)]['helpful']!=int(m.group(2)): print('VOTES',f[:2],i,m.group(0),rows[m.group(1)]['helpful'])
        for x in re.findall(r'\b[NP]\d{1,3}\b',l):
            if x not in rows: print('NO SUCH REVIEW',f[:2],i,x)
print(ok,'quotes stand in the named review,',bad,'do not')
