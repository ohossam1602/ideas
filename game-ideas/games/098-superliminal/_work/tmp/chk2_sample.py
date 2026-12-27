import json,re,random
base='/home/user/gmwork/games/098-superliminal/_work/'
used=set(re.findall(r'^== ([NP]\d+)',open(base+'tmp/rep1_sample.txt',encoding='utf8').read()+open(base+'tmp/rep1_sample2.txt',encoding='utf8').read(),re.M))
rv=[json.loads(l) for l in open(base+'reviews/raw.jsonl',encoding='utf8')]
neg=[d for d in rv if d['kind']=='negative' and d['n'] not in used]
random.seed(9802)
s=random.sample(neg,60)
print(len(used),len(neg))
for d in s: print('==',d['n'],d['language'][:4],(d['text'] or '').replace('\n',' / ')[:1500])
