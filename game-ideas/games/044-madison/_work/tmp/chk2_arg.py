import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8')]
rx=re.compile(r"argentin|argentyn|argentinien|аргентин|阿根廷|아르헨|アルゼンチン|🇦🇷|latinoam|latino\b|latam|latin americ|sudamer|south americ|🇩🇴|dominican",re.I)
for r in R:
    if r['n'].startswith('P') and rx.search(r['text']):
        t=r['text'].replace('\n',' ')
        m=rx.search(t)
        a=max(0,m.start()-70); b=min(len(t),m.end()+70)
        print(r['n'],'::',t[a:b])
