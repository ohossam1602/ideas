import gzip,hashlib,re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
C='D:/Omar Games/tools/state/cache/'
u='https://steamcommunity.com/achievements/5644030'
t=gzip.decompress(open(C+hashlib.sha1(u.encode()).hexdigest()+'.gz','rb').read()).decode('utf-8','replace')
t=t.replace('\\\\"','"').replace('\\"','"')
keys=sorted(set(re.findall(r'"([a-z_]*percent[a-z_]*)"',t))); print(keys)
names={}
for m in re.finditer(r'"internal_key":(\d+),"api_name":"([A-Z_0-9]+)","name":"(.*?)","description"',t): names[m.group(1)]=m.group(3)
print(len(names))
i=t.find('percent'); print(t[i-300:i+300])
m=re.search(r'"percentages":\{([^}]*)\}',t)
pc={k:float(v) for k,v in re.findall(r'"(\d+)":([\d.]+)',m.group(1))}
print(len(pc))
print(' | '.join(f'{names[k]} {pc[k]:.1f}' for k in sorted(names,key=lambda k:-pc.get(k,0))))
now={names[k]:pc[k] for k in names}
p='../02-content.md'
s=open(p,encoding='utf-8').read()
a=s.index('## All 43 achievements'); b=s.index('**A gift for designers:**')
block=s[a:b]; out=[]; done=0; missing=[]
for line in block.split('\n'):
    if line.startswith('| Name | Task | Players |'):
        out.append('| Name | Task | 17 Dec | 25 Dec |'); continue
    if line.startswith('|---|---|---|'):
        out.append('|---|---|---|---|'); continue
    m=re.match(r'^\| (.+?) \| (.+?) \| ([\d.]+%) \|$',line)
    if m:
        n=m.group(1)
        if n not in now: missing.append(n)
        else: line=f'| {n} | {m.group(2)} | {m.group(3)} | {now[n]:.1f}% |'; done+=1
    out.append(line)
block='\n'.join(out)
old='Text from Steam; share of players on 17 December 2026, one day after release (tontics.org from Steam\'s statistics page).'
new='Text from Steam. Share of players on 17 December 2026, one day after release (tontics.org from Steam\'s statistics page), and on 25 December, nine days after (Steam\'s achievement page).'
assert block.count(old)==1
block=block.replace(old,new)
print(done, missing)
if done==43 and not missing:
    open(p,'w',encoding='utf-8',newline='\n').write(s[:a]+block+s[b:])
    print('written')
