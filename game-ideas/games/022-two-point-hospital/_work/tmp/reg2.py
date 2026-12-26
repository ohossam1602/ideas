import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
p=re.compile(r'sandbox|sand box|sandkasten|沙盒|песочниц|bac à sable|caixa de areia|free ?mode|hospital pass',re.I)
q=re.compile(r'hospital pass|sign|regist|account|log|load|save|dlc|载|存档|注册|登录|dlc|загруз|сохран|аккаунт|speicher|laden|anmeld',re.I)
seen=[r for r in rows if r['kind']=='negative' and r['n'] and r['date']>='2024-01-01' and p.search(r['text'])]
print(len(seen))
for r in seen:
    t=' '.join(r['text'].split())
    m=q.search(t)
    if m: print(r['n'],r['date'],r['language'],t[max(0,m.start()-60):m.start()+90])
