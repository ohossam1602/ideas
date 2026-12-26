import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
base='D:/Omar Games/games/020-electrician-simulator/_work/'
d={}
for l in open(base+'reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); d[r['n']]=r
# arguments: N12:regex  (width as optional third part N12:regex:300)
for a in sys.argv[1:]:
    parts=a.split(':')
    n=parts[0]; pat=parts[1]; w=int(parts[2]) if len(parts)>2 else 200
    r=d.get(n)
    if not r: print('==',n,'NOT THERE'); continue
    t=(r.get('text') or '').replace('\n',' ')
    m=re.search(pat,t,re.I)
    head='== %s %s %s h%s hrs %s/%s' % (n,r.get('language'),r.get('date'),r.get('helpful'),r.get('hours_then'),r.get('hours_total'))
    if m:
        print(head,'|',t[max(0,m.start()-w):m.end()+w])
    else:
        print(head,'| NO MATCH for',pat,'| start:',t[:w*2])
    if r.get('developer_answer'):
        an=str(r['developer_answer']).replace('\n',' ')
        m2=re.search(pat,an,re.I)
        if m2: print('   ANSWER:',an[max(0,m2.start()-w):m2.end()+w])
