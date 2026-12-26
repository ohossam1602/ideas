import json,re
rows=[r for r in (json.loads(l) for l in open('../../reviews/raw.jsonl',encoding='utf-8')) if r['n']]
pats={
 'open world (manual 14 neg)': r"open.?world|monde ouvert|offene[n]? (Welt|World)|mundo abierto|mundo aberto|otwarty świat|открыт\w+ мир|오픈 ?월드|オープンワールド|开放世界|開放世界|açık dünya",
 'unwrap (13/10)': r"unwrap|auspacken|déemball|desembrul|desenvolver|развернуть|포장을? ?(풀|뜯|벗)|包装.{0,6}(打开|拆)|拆开|开包|包み.{0,8}(開|はが)",
 'lifeless/generic/asset (30)': r"lifeless|generic|asset",
 'troll/stranger (32/21)': r"troll|griefer|grief|random(s)?\b|stranger|toxic|public lobb",
}
for k,p in pats.items():
    rx=re.compile(p,re.I)
    n=sum(1 for r in rows if r['kind']=='negative' and rx.search(r['text']))
    q=sum(1 for r in rows if r['kind']=='positive' and rx.search(r['text']))
    print(k,'-> neg',n,'pos',q)
