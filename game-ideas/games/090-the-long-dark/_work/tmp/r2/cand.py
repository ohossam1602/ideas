# cand.py neg "codes" "regex" n width : sentences of the reviews with one of the codes that match
import json,sys,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
k,codes,rx,n=sys.argv[1],set(sys.argv[2].split()),sys.argv[3],int(sys.argv[4]); lang=sys.argv[5] if len(sys.argv)>5 else 'english'
D={x['n']:x for x in json.load(open('all.json'))}
C={}
for l in open(f'codes-{k}.tsv'):
    p=l.rstrip('\n').split('\t'); C[p[0]]=set(' '.join(p[1:]).split())
R=[D[i] for i in C if C[i]&codes and i in D and (lang=='all' or D[i]['language']==lang)]
R.sort(key=lambda x:-x['helpful']); c=0
for x in R:
    S=re.split(r'(?<=[.!?\n])\s+',x['text']); h=[s.strip() for s in S if re.search(rx,s,re.I) and 15<len(s)<260]
    if h:
        print(x['n'],round(x['hours_then'] or 0),x['date'][:7],x['helpful'],'|',' // '.join(h[:3])); c+=1
        if c>=n: break
