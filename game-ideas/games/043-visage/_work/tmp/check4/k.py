exec(open('/home/claude/gmwork/games/043-visage/_work/tmp/check4/c.py').read().split("if __name__")[0])
def lst(key):
    for l in open(B+'notes.md',encoding='utf-8').read().split('## RECOUNT')[1].splitlines():
        if l.startswith('- '+key) : return set(re.sub(r'.*?\): ','',l.replace('(counted in check 3, not by me)',''),count=1).split())
p=lst('09-9'); ph=set(n for n,_ in hits('n-price',1,1,1)); print('price',len(p),'not reached',p-ph)
r=[int(x) for x in lst('09-11:')]; print('11 after 110',[sum(a<x<=a+100 for x in r) for a in range(110,995,100)])
st=set(n for n,_ in hits('n-story',1,1,1)); print('story list',len(st)); old=set(l.split()[0] for l in open(B+'tmp/h-n-story.txt',encoding='utf-8') if l.strip()); print('their file',len(old),sorted(old-st)[:30]); print('counted not hit',lst('09-7:')-st)
for k,t in [('09-2:','n-bore'),('09-3:','n-ctrl'),('09-5:','n-slow'),('09-8:','n-death'),('09-6:','n-san'),('09-10:','n-dark'),('09-1:','n-lost'),('09-4:','n-bug'),('08-3:','p-house'),('08-2:','p-fright'),('08-5:','p-story'),('08-7:','p-js')]:
    print(k,'counted without a hit',len(lst(k)-set(n for n,_ in hits(t,1,1,1))))
for r in rs:
    for m in re.finditer(r'(Lucy|Люси|露西|루시|ルーシー)',r['text']):
        w=r['text'][max(0,m.start()-90):m.end()+110]
        if re.search(r'\d+([.,]\d+)?( ?(-|to|bis|~) ?\d+)? ?(hours?|hrs?|h\b|час|Stunden|小时|시간|時間|heures|horas)|(one|two|three|four|five|six) hours',w): print('LUCY',r['n'],re.sub(r'\s+',' ',w)); break
