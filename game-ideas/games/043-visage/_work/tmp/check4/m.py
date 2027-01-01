exec(open('/home/claude/gmwork/games/043-visage/_work/tmp/check4/c.py').read().split("if __name__")[0])
k={}; exec(open(B+'tmp/kw.py',encoding='utf-8').read().split('import')[0] if False else '\n'.join(l for l in open(B+'tmp/kw.py',encoding='utf-8') if re.match(r'[A-Z]+=r"',l)),k)
for n in ('SOUND','PT','RANDOM','PERF','LIGHT','JUMP'): print(n,sum(1 for r in rs if r['n'][0]=='P' and re.search(k[n],r['text'],re.I)))
print('PT case',sum(1 for r in rs if r['n'][0]=='P' and re.search(k['PT'],r['text'])))
allh=set(n for t in T if T[t][0]=='N' for n,_ in hits(t,1,1,1))
cnt=set()
for l in open(B+'notes.md',encoding='utf-8').read().split('## RECOUNT')[1].splitlines():
    m=re.match(r'- 09-.*?\(N\): (.*)',l)
    if m: cnt|=set(m[1].split())
no=[l.split()[0] for l in open(B+'tmp/none.txt',encoding='utf-8') if re.match(r'\d+ ',l)]
print('none.txt',len(no),'with a hit in some list',len([n for n in no if n in allh]),'now counted',len([n for n in no if n in cnt]))
M='/home/claude/gmwork/games/043-visage/'
for f,o in [('00-overview.md','but the last look in the Wiki article (2019) found no news since (Wiki)'),('03-progression-and-economy.md','about 3 hours for two players who do not say which chapter (N460, P761)'),('09-what-players-disliked.md','the 116 negative reviews that no list caught were looked at too (their first 300 characters)'),('09-what-players-disliked.md','8 in all name the missing virtual reality (the last one N559).'),('11-how-ours-could-be-better.md','keep the house (praised by 26% of the happy players) and the dread (47%)'),('12-sources.md','historia, final, trama'),('00-overview.md','July 2025')]:
    print(f,open(M+f,encoding='utf-8').read().count(o),o[:50])
