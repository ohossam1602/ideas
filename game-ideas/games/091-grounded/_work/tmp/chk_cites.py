# lists every cited review number per file, with length and language, to see non-existing ones
import json,re,glob,collections
base='/home/user/gmwork/games/091-grounded/'
D={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); D[d['n']]=d
c=collections.Counter()
for f in sorted(glob.glob(base+'[01][0-9]-*.md')):
    for n in re.findall(r'\b[NP]\d{1,3}\b',open(f,encoding='utf8').read()): c[n]+=1
print(len(c),'numbers; missing:',[n for n in c if n not in D])
print(c.most_common(40))
print(list(D['P1'].keys()))
# achievements check etc: words in the manual
