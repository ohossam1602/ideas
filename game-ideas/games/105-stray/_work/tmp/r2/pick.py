import json,re,sys
R={r['n']:r for r in json.load(open('all.json'))}; C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(f): n,c=l.rstrip('\n').split('\t'); C[n]=set(c.split())
def b(k,code,rx,m=6,lang='english',mx=230):
    print(f'## {k} {code} {lang}'); o=[]
    for n in C:
        if n[0]!=k or not n[1].isdigit() or not C[n]&set(code.split()) or (R[n]['language']=='english')!=(lang=='english'): continue
        t=re.sub(r'\s+',' ',R[n]['text'])
        for s in re.split(r'(?<=[.!?。！？])\s*',t):
            if re.search(rx,s,re.I) and 18<len(s)<mx: o.append((R[n]['helpful'],n,s)); break
    for h,n,s in sorted(o,reverse=True)[:m]: print(h,n,f"{(R[n]['hours_then'] or 0):.0f}h",R[n]['language'][:4],s)




def d(k,code,m,rx='.',skip=''):
    print('##',code); o=sorted(((R[n]['helpful'] or 0,n) for n in C if n[0]==k and code in C[n] and n[1].isdigit()),reverse=True); i=0
    for h,n in o:
        t=re.sub(r'\s+',' ',R[n]['text'])
        x=[s for s in re.split(r'(?<=[.!?。！？])\s*',t) if re.search(rx,s,re.I) and 15<len(s)<260]
        if x and n not in skip.split(): print(h,n,f"{R[n]['hours_then'] or 0:.0f}h",R[n]['language'][:5],x[0]); i+=1
        if i>=m: break
d('P','+k',10,r'scratch|knock|nap|царап|спать|抓|推|rasc|dorm'); d('P','+x',8,r'roof|explor|исслед|探索|曲がり|explorar'); d('P','+q',10,r'relax|calm|peace|спокой|расслаб|治愈|放松|癒|relaj'); d('P','+u',8,r'soundtrack|music|музык|音乐|BGM|trilha|música')
d('P','+V',10,r'detail|детал|细节|detalh|detall|細部|細か'); d('P','+z',8,r'puzz|головолом|загад|解谜|解密|puzl|rätsel|énigm'); d('P','+t',8,r'contr|управл|操作|steuer|commande'); d('P','+o',10,r'deck|optim|оптими|优化|fps|runs|laptop'); d('P','+d',8,r'achiev|достиж|成就|conquis|logro|platin|100 ?%|second|втор'); d('P','+v',8,r'pac(e|ing)|new|разн|节奏|varied|variety|mix')
d('P','+b',8,r'b-?12|drone|друг|robô|robot'); d('P','+n',12,r'daughter|\bson\b|girlfr|wife|дочк|doч|hij[ao]|filh|女儿|kinder|начинающ|beginner|first game|new to|enfant|сын'); d('P','+e',8,r'end(ing)?\b|конц|финал|结局|final|ラスト|エンディング'); d('P','+f',5); d('P','+h',8,r'chase|zurk|tens|adrenal|погон|追|persecu|persegui|run'); d('P','+i',8,r'uniqu|idea|идея|创意|original|cat'); d('P','+p',6,r'worth|стоит|值|vale|price'); d('P','+y',14,r'cry|cried|tear|плак|слез|哭|泪|chor|llor|泣')
d('P','+L',8,r'my (own |old |late )?cat|мой кот|мое[йг]о? кот|我家|家猫|mi gat|meu gat|meine katze|うちの')
