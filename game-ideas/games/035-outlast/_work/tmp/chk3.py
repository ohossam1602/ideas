import json,re
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8') if l.strip()]
N=[r for r in R if r['kind']=='negative' and r.get('text')]
P=[r for r in R if r['kind']=='positive' and r.get('text')]
js=r"jump ?-?scare|jumpscare|jump-scare|скример|скрімер|скриммер|screamer|sustos|jumpscares|跳吓|突脸|跳脸|惊吓|jump ?scary|ジャンプスケア|ドッキリ|점프 ?스케어|갑툭튀|susto|straszaki|jumpscare'y|ani korkut"
rx=re.compile(js,re.I)
h=[r for r in N if rx.search(r['text'])]
print('neg jumpscare mentions',len(h),'of',len(N))
print('refunded neg',sum(r['refunded'] for r in N),'pos',sum(r['refunded'] for r in P))
import statistics
hn=sorted(r['hours_then'] for r in N)
print('median neg h',statistics.median(hn),'q1',hn[len(hn)//4])
hp=sorted(r['hours_then'] for r in P)
print('median pos h',statistics.median(hp))
short=r"(too short|very short|so short|pretty short|quite short|short game|too little content|4.{0,6}hours|5.{0,6}hours|коротк|слишком коротк|çok kısa|muito curto|muy corto|zu kurz|za krótk|太短|짧)"
rs=re.compile(short,re.I)
h2=[r for r in N if rs.search(r['text'])]
print('neg short',len(h2), sum(r['date']<'2017-04-01' for r in h2))
batt=r"batter|батар|pil\b|piller|bateri|baterí|bateria|batterie|电池|電池|배터리|bateryj|аккумул"
rb=re.compile(batt,re.I)
print('neg battery mentions',sum(bool(rb.search(r['text'])) for r in N),'pos',sum(bool(rb.search(r['text'])) for r in P))
