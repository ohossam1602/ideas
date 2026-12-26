import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rs=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
neg=[d for d in rs if d['kind']=='negative']; pos=[d for d in rs if d['kind']=='positive']
print('neg',len(neg),'pos',len(pos))
late=[d for d in neg if d['date'][:4] in('2025','2026')]
print('neg 2025-26',len(late))
tech=re.compile(r"crash|black screen|freez|won.?t (start|open|launch|run|load)|doesn.?t (work|start|open|launch|run)|not (working|work|start|open|launch)|does not (work|start|open|launch)|can.?t (play|open|start|launch)|bug|glitch|lag|flicker|resolution|fullscreen|full screen|window|settings|option|volume|pause|esc\b|escape|вылет|не запуска|не работает|черный экран|чёрный экран|зависа|баг|настро|crasha|não (abre|funciona|inicia)|no (abre|funciona|inicia)|çöküyor|açılmıyor|hata|wirft|stürzt|absturz|闪退|崩溃|黑屏|打不开|튕|실행",re.I)
h=[d for d in late if tech.search(d['text'])]
print('late tech matches',len(h))
for d in h: print(d['n'],d['date'],re.sub(r'\s+',' ',d['text'])[:110])
