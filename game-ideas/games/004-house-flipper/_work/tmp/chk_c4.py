import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open('D:/Omar Games/games/004-house-flipper/_work/reviews/raw.jsonl',encoding='utf-8')]
p=re.compile(r"no (feedback|consequences?|reward|praise|reaction|point|recognition)|(does ?n[o']t|don'?t|doesnt) (matter|care)|without consequences?|no matter (what|how) you|(still|even)[^.!?]{0,40}100 ?%|100 ?%[^.!?]{0,40}(anyway|no matter|even)|nobody (cares|thanks)|no (sense of )?(accomplishment|achievement|progression)|没有(反馈|意义|成就感)|不在乎|无所谓|ничего не меняет|без разницы|не важно",re.I)
for kind in ('negative','positive'):
    hits=[r['n'] for r in rows if r['kind']==kind and p.search(r['text'])]
    print(kind,len(hits)); print(' '.join(hits[:80]))
