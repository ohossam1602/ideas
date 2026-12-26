import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8')]
rx=re.compile(r"argentin|argentyn|аргентин|阿根廷|아르헨|アルゼンチン|🇦🇷|latinoam|latino\b|\blatam\b|latin americ|sudamer|south americ|🇩🇴|dominican",re.I)
rx2=re.compile(r"mi pa[ií]s|nuestro pa[ií]s|del pa[ií]s|compatriot|orgull|nacional\b|paisan|meu pa[ií]s|nosso pa[ií]s|my country|pibes|boludo.{0,40}juego",re.I)
a=[r['n'] for r in R if r['n'].startswith('P') and rx.search(r['text'])]
b=[r for r in R if r['n'].startswith('P') and not rx.search(r['text']) and rx2.search(r['text'])]
print('country words, positive:',len(a))
print('other pride words without country words:',len(b))
for r in b:
    t=r['text'].replace('\n',' '); m=rx2.search(t)
    print(r['n'],'::',t[max(0,m.start()-60):m.end()+60])
