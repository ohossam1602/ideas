import json,re,sys
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
print(len(R), R[0].keys())
pat=re.compile(r'(press|push|tap|spam|mash|hit|hold|click)\w*.{0,40}(button|"?A"?\b|X\b)|button.{0,40}(repeat|over and over|again)|bouton|appuy|taste.{0,20}(drück|hämm)|кнопк|按.{0,6}(键|鍵|鈕|钮)|連打|버튼|botón|botao|botão|pulsante|przycisk',re.I)
for r in R:
    n=r.get('n'); t=r.get('text') or ''
    for m in pat.finditer(t):
        s=t[max(0,m.start()-70):m.end()+90].replace('\n',' ')
        print(n,r.get('language'),r.get('helpful'),'|',s)
        break
