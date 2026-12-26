import json,re
rows=[r for r in (json.loads(l) for l in open('../../reviews/raw.jsonl',encoding='utf-8')) if r['n']]
rx=re.compile(r"unwrap|un-wrap|already wrapped|after (it is |it's )?wrapp|once (it'?s )?wrapped|can'?t (be )?(undone|open)|top bun|forgot.{0,40}(wrap|bun|sauce)|wrap.{0,60}(undo|open|remove|fix|back)|(undo|remove|take off).{0,60}(sauce|ketchup|mayo|mustard|wrap)|auspacken|wieder öffnen|wieder aufmachen|déballer|remballer|desembrulhar|desembalar|развернуть|распаковать|포장.{0,10}(풀|뜯|취소|다시)|包装.{0,8}(打开|拆开|拆掉)|拆开|包好.{0,8}(不能|无法)|包み.{0,10}(開|やり直|戻)|ambalaj.{0,30}(aç|geri)",re.I)
hit=[r for r in rows if rx.search(r['text'])]
print(len(hit), sum(1 for r in hit if r['kind']=='negative'), sum(1 for r in hit if r['kind']=='positive'))
for r in hit:
    t=r['text'].replace(chr(10),' '); m=rx.search(t); print(r['n'],':',t[max(0,m.start()-50):m.end()+70])
