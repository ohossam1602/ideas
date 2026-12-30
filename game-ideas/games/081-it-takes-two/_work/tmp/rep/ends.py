import json,re,glob
B='/home/user/gmwork/games/081-it-takes-two/_work/'
rows={}
for l in open(B+'reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
cut={};order=[]
for f in sorted(glob.glob(B+'reviews/*-0*.txt')):
    for line in open(f,encoding='utf-8'):
        m=re.match(r'\[([NP]\d+) \|',line); c=re.search(r'\[\+(\d+) characters\]\s*$',line)
        if m and c: cut[m.group(1)]=int(c.group(1)); order.append(m.group(1))
print(len(cut),sum(cut.values()), sum(v for k,v in cut.items() if k[0]=='N'))
from collections import Counter
C=Counter(); 
for n in order: C[rows[n]['language']]+=cut[n]
print(C.most_common())
out=[];size=0;part=1;LIM=27000
def w():
    global out,size,part
    if out:
        open(B+'tmp/rep/end-%02d.txt'%part,'w',encoding='utf-8').write('\n'.join(out)+'\n'); print(part,len('\n'.join(out)),out[0][:9],out[-1][:9]); part+=1; out=[];size=0
for n in order:
    t=re.sub(r'\s+',' ',rows[n]['text']).strip(); t=re.sub(r'\[/?(b|i|u|h\d|list|\*|quote|table|tr|td|th|hr|spoiler|strike|olist)\]','',t)
    s='[%s %s] …%s'%(n,rows[n]['language'][:7],t[-(cut[n]+25):])
    # split very long lines so Read shows them
    if size+len(s)>LIM: w()
    out.append(s); size+=len(s)+1
w()
