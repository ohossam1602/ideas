import re,json,sys,io,statistics
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
R=[r for r in R if r.get('n') and r['kind']=='negative']
p=re.compile(r're-?start|start(ing|ed)? (all |completely )?(over|again|back|from)|back to (the )?(beginning|start|square|day ?(1|one))|from (the )?(beginning|start|scratch|day ?(1|one))|one (mistake|customer|order|unhappy|impatient|failed|bad|dish|cup)|single (failed |unhappy )?(mistake|customer)|lose (everything|all|your progress|progress)|reset|redo|replay.{0,20}(day|level|map)|从头|從頭|重新|重来|重來|重开|重開|最初から|やり直|처음부터|다시 시작|de zéro|recommenc|von vorn|neu (an|be)|empezar|desde (el )?(inicio|principio|cero)|zera|com[eè]ç|с начала|заново|сначала',re.I)
h=[]
for r in R:
    t=re.sub(r'\s+',' ',r['text'])
    m=p.search(t)
    if m:
        h.append(r['hours_then']); print(r['n'],r['hours_then'],'|',t[max(0,m.start()-60):m.end()+60])
print('HITS',len(h),'median',statistics.median(h))
