import json,re
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8') if l.strip()]
N=[r for r in R if r['kind']=='negative' and r.get('text')]
rx=re.compile(r"\bending\b|\bend\b of the (game|story)|the end(ing)? (is|was)|конц(овк|е)|\bsonu\b|\bfinal\b.{0,25}(ruim|péssimo|malo|horrible|del juego|do jogo)|結局|结局|zakończen|\bende\b|finale|\bfin\b du jeu",re.I)
h=[r for r in N if rx.search(r['text'])]
print(len(h),'negative mention the end, of',len(N))
