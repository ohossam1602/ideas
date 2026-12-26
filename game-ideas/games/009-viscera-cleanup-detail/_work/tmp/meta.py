import re,json,glob
R={}
for line in open('reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(line); R[d['n']]=d
bad=[];n=0
for f in sorted(glob.glob('../[01]*.md')):
    t=open(f,encoding='utf-8').read()
    for m in re.finditer(r'\b([PN]\d{1,4})\b((?:,| with)\s*[^;)\n]{0,60})',t):
        ref,tail=m.group(1),m.group(2)
        tail=re.split(r'\b[PN]\d{1,4}\b',tail)[0]
        if ref not in R: continue
        d=R[ref]
        for v in re.findall(r'([\d,]+)\s*(?:helpful|votes)',tail):
            n+=1
            x=int(v.replace(',',''))
            if x!=d['helpful']: bad.append((f[3:5],ref,'votes',x,d['helpful']))
        for h in re.findall(r'([\d.]+)\s*(?:hours|h)\b',tail):
            n+=1
            x=float(h)
            if not (abs(x-(d['hours_total'] or 0))<=1 or abs(x-(d['hours_then'] or 0))<=1): bad.append((f[3:5],ref,'hours',x,d['hours_total'],d['hours_then']))
print("checked",n,"bad",len(bad))
for b in bad: print(b)
