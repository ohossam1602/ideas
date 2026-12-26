import json, sys, re
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/045-bendy-and-the-ink-machine/_work/reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in R if r['kind']=='negative']; pos=[r for r in R if r['kind']=='positive']
def hit(rs,pat): return [r for r in rs if re.search(pat,r['text'],re.I)]
err=r'fetch|back and forth|backtrack|go get|collect|errand|tedious|repetit|walk(ing)? (around|back)|get (this|that|something)|find (\d+|three|five|six)|бегать|туда-сюда|туда и обратно|принеси|поди найди|сбор|go fetch|busca|buscar|coletar|ida e volta|vai e volta|recoger|跑腿|来回|找东西|收集|反复|반복|심부름|왔다|hin und her|holen|sammeln|aller.retour|chercher|récupér'
bug=r'bug|glitch|softlock|soft.lock|save|crash|stuck|broken|corrupt|won.t (load|open|start)|баг|вылет|сохран|застр|зависа|сломан|salvar|salvo|trava|bug|guardar|partida|闪退|存档|卡死|卡住|버그|저장|튕|speicher|absturz|sauvegard|plant'
print('neg',len(neg),'errand-kw',len(hit(neg,err)),'bug-kw',len(hit(neg,bug)))
print('pos errand-kw', len(hit(pos,err)), 'bug-kw', len(hit(pos,bug)))
bio=r'bioshock|bio shock|биошок|生化奇兵|바이오쇼크|バイオショック'
boris=r'boris|борис|鲍里斯|鮑里斯|보리스|ボリス|波利斯|鲍利斯'
alice=r'alice|алис|爱丽丝|愛麗絲|앨리스|アリス'
henry=r'henry|генри|亨利|헨리|ヘンリー'
joey=r'joey|джо[йи]|乔伊|喬伊|조이|ジョーイ'
for nm,p in [('bio',bio),('boris',boris),('alice',alice),('henry',henry),('joey',joey)]:
    a=len(hit(neg,p)); b=len(hit(pos,p)); print(nm,a+b,'neg',a,'pos',b)
