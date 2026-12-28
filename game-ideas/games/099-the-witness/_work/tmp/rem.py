import json,re,glob
B='/home/claude/gmwork/games/099-the-witness/_work/'
D={}
for l in open(B+'reviews/raw.jsonl'):
    d=json.loads(l);D[d['n']]=d
cut={}
for f in sorted(glob.glob(B+'reviews/*tive-*.txt')):
    for l in open(f):
        m=re.match(r'\[([NP]\d+) \|',l);
        if m:
            k=re.search(r'\[\+(\d+) characters\]\s*$',l)
            cut[m[1]]=int(k[1]) if k else 0
rest=open(B+'tmp/rest.txt').read().split()
print(len(rest),sum(1 for n in rest if cut.get(n,0)==0),[n for n in rest if not cut.get(n)][:10],sum(cut.get(n,0) for n in rest))
def tok(s):
    a=sum(1 for c in s if ord(c)<0x250); h=sum(1 for c in s if ord(c)>=0x1100); return a/3.6+h*1.15+(len(s)-a-h)*0.5
i=1;buf='';t=0;tot=0
def flush():
    global i,buf,t
    if buf: open(B+f'tmp/rem{i:02d}.txt','w').write(buf);print(i,len(buf),int(t));i+=1
    buf='';t=0
for n in rest:
    s=re.sub(r'\s+',' ',D[n]['text']).strip(); k=cut[n]
    s=s[-(k+25):]
    # break long lines for the Read tool
    parts=[s[j:j+1500] for j in range(0,len(s),1500)]
    r=f"[{n} {D[n]['date'][:4]}] "+'\n'.join(parts)+'\n'
    q=tok(r)+12
    if t+q>20500: flush()
    buf+=r;t+=q;tot+=q
flush();print(int(tot))
