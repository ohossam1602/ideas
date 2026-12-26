import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8')]
N=[r for r in R if r['n'].startswith('N')]
N.sort(key=lambda r:int(r['n'][1:]))
pat=re.compile(r"motion|nause|sick|dizz|head.?bob|bobbing|headbob|vomit|puke|mareo|mare[ao]|náuse|enjoo|enjôo|укача|тошн|眩暈|暈|晕|멀미|mal de|übel|schwindel|chorob|mdłoś|baş dön|mide bulan|headache|camera shake|shaky|shaking", re.I)
hits=[(r['n'],r['date']) for r in N if pat.search(r['text'])]
print(len(N), N[0]['n'],N[0]['date'],N[-1]['n'],N[-1]['date'])
print(len(hits))
print([h for h in hits if int(h[0][1:])<=124])
r124=[r for r in N if int(r['n'][1:])<=124]
print('124th',r124[-1]['n'],r124[-1]['date'], 'before 12 July', sum(1 for r in N if r['date']<'2022-07-13'))
