import json,re
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8') if l.strip()]
N=[r for r in R if r['kind']=='negative' and r.get('text')]
rx=re.compile(r"(too|very|so|really|pretty|quite|extremely|fairly|is|was|it's|game is|very, very) short|short game|short and|not long enough|коротк|проход(ится)? за \d|çok kısa|oyun kısa|(muito|bem) curto|curto demais|(muy|demasiado) corto|zu kurz|sehr kurz|za krótk|太短|很短|短すぎ|짧",re.I)
h=[r for r in N if rx.search(r['text'])]
for r in h:
    m=rx.search(r["text"]); s=max(0,m.start()-60); print(r["n"], r["date"], "$" if re.search(r"\$|dollar|price|worth|money|€|£|руб|денег|цен|para|preço|precio|preis|价|円",r["text"],re.I) else "-", r["text"][s:m.end()+50].replace(chr(10)," "))
print(len(h))
import collections
print(sorted(collections.Counter(r['date'][:4] for r in h).items()))
