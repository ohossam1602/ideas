import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
p=re.compile(r'hospital pass|sign.?up|signing up|regist|newsletter|create an? account|log ?in|e-?mail|账号|注册|登录|계정|аккаунт|регистрац|konto|anmeld|cuenta|inscri',re.I)
for since in ('2023-01-01','2024-01-01'):
    m=[r for r in rows if r['kind']=='negative' and r['n'] and r['date']>=since and p.search(r['text'])]
    print(since,len(m), 'sandbox-load related', len([r for r in m if re.search(r'sandbox|sand box|save|load|沙盒|存档',r['text'],re.I)]))
    if since=='2023-01-01':
        for r in m: print(r['n'],r['date'],r['language'],' '.join(r['text'].split())[:110])
