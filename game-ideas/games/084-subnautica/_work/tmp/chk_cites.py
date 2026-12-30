# every P/N number in the manual with its line, to test for wrong citations: prints the sentence and the text length/language
import re,json,sys,glob
R={}
for l in open('_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l)
    if d.get('n'): R[d['n']]=d
cnt={}
for f in sorted(glob.glob('[01]*.md')):
    for i,l in enumerate(open(f,encoding='utf8'),1):
        for m in re.finditer(r'\b([NP]\d{1,4})\b',l):
            cnt.setdefault(m[1],[]).append((f[:2],i,l[max(0,m.start()-150):m.end()+20].replace('\n',' ')))
short=[(k,v) for k,v in cnt.items() if k in R and len(R[k]['text'])<900]
print(len(cnt),'cited;',len(short),'short texts;', [k for k in cnt if k not in R])
for k,v in sorted(short,key=lambda x:(x[0][0],int(x[0][1:]))):
    print('##',k,R[k]['language'],'|',R[k]['text'][:650].replace('\n',' '))
    for a in v[:4]: print('    >>',a[0],a[1],a[2])
