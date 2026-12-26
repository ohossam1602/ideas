import sys, json, re
sys.stdout.reconfigure(encoding='utf-8')
rows={r['n']:r for r in (json.loads(l) for l in open(r'D:/Omar Games/games/012-cooking-simulator/_work/reviews/raw.jsonl',encoding='utf-8') if l.strip())}
def norm(s):
    s=s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
    return re.sub(r'\s+',' ',s).strip().lower()
for f in sys.argv[1:]:
    text=open(f,encoding='utf-8').read()
    bad=0; ok=0; noref=0
    for m in re.finditer(r'"([^"\n]{8,}?)"',text):
        q=m.group(1)
        if len(q.split())<4: continue
        after=text[m.end():m.end()+110]
        ref=re.search(r'\b([NP]\d{1,3})\b(.{0,60}?)\)',after) or re.search(r'\(([NP]\d{1,3})\b',after)
        if not ref: noref+=1; continue
        n=ref.group(1); r=rows.get(n)
        if not r: print('NO SUCH REVIEW',n,q); bad+=1; continue
        seg=after[:ref.end()+40]
        if 'translated' in seg: 
            continue
        parts=[p.strip(' .') for p in q.split('...') if p.strip(' .')]
        if all(norm(p) in norm(r['text']) for p in parts): ok+=1
        else: print('NOT IN',n,':',q); bad+=1
        h=re.search(r'(\d+) helpful',after[:80])
        if h and int(h.group(1))!=r['helpful']: print('HELPFUL',n,h.group(1),'is',r['helpful'])
        hp=re.search(r'(\d+) h played',after[:80])
        if hp and abs(float(hp.group(1))-r['hours_then'])>1.0: print('HOURS',n,hp.group(1),'is',r['hours_then'])
    print(f.split('/')[-1],'ok',ok,'bad',bad,'without review number',noref)
