import json,re,sys,glob
sys.stdout.reconfigure(encoding="utf-8")
win=r"window|fenêtre|finestr|ventana|janela|fenster|okn[ao]|окн|窗|창문|창|窓|pencere"
lig=r"light|bright|dark|sun|svetl|светл|темн|明|亮|暗|밝|어두|jasn|ciemn|hell|dunkel|aydınl|karanl|claro|oscur|escur|lumi"
pat=re.compile(rf"(({win})[^.!?\n。！？]{{0,80}}({lig}))|(({lig})[^.!?\n。！？]{{0,80}}({win}))",re.I)
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
n=0
for r in rows:
    m=pat.search(r['text'])
    if m: n+=1; s=max(0,m.start()-60); print(r['n'],'|',' '.join(r['text'][s:m.end()+60].split()))
print('reviews',n)
for f in glob.glob('pages/*.txt'):
    t=open(f,encoding='utf-8',errors='ignore').read()
    for m in re.finditer(r"[^.\n]{0,120}(dirty window|clean(ed|ing)? (the )?window)[^.\n]{0,160}",t,re.I):
        if re.search(r"light|bright|dark|sun",m.group(0),re.I): print(f[:80],'|',m.group(0)[:260])
