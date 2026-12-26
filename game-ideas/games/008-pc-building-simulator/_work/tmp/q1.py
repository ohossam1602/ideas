import re,json,sys,glob,io
sys.stdout.reconfigure(encoding='utf-8')
base='.'
rev={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    j=json.loads(l); rev[j['n']]=j
files={f.split('\\')[-1][:2]:f for f in glob.glob('*.md')}
items=[]
for l in open('_work/tmp/quotes.txt',encoding='utf-8'):
    m=re.match(r"\s*- (\d\d): (['\"])(.*)\2(?: \(([NP]\d+)\))?: (.*)$",l.rstrip('\n'))
    if m: items.append((m.group(1),m.group(3),m.group(4),m.group(5)))
    elif l.startswith(' - '): print('UNPARSED',l.strip())
print(len(items),'items')
for k,(fn,q,num,why) in enumerate(items):
    txt=open(files[fn],encoding='utf-8').read().split('\n')
    hit=[i for i,line in enumerate(txt) if q in line]
    if not hit:
        hit=[i for i,line in enumerate(txt) if q[:30] in line]
    for i in hit[:2]:
        line=txt[i]
        p=line.find(q[:25])
        ctx=line[max(0,p-110):p+len(q)+90]
        nums=re.findall(r'\b[NP]\d{1,4}\b',ctx)
        langs=['%s:%s'%(n,rev[n]['language'] if n in rev else '?') for n in dict.fromkeys(nums)]
        print('#%d %s:%d [%s] %s'%(k+1,fn,i+1,','.join(langs),ctx))
    if not hit: print('#%d %s NOTFOUND %s'%(k+1,fn,q))
