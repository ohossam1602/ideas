import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
N=[r for r in R if r['kind']=='negative' and r['text'].strip()]
rx=r"\bquit\b|gave up|giving up|stopped playing|uninstall|didn'?t finish|could ?n.?t finish|not finish|never finish|refund|бросил|дропн|забросил|не смог пройти|не прош[её]л|удалил|弃|放弃|退款|bıraktım|sildim|abandon|desist|parei|dropp|larguei|deinstall|abgebrochen"
h=[r for r in N if re.search(rx,r['text'],re.I)]
print(len(h))
cats={'save':r'sav(e|ing)|checkpoint|сохран|存档|kayıt|guard|salv|speicher','bug':r'bug|glitch|stuck|crash|баг|застр|卡|闪退|bloque|hata|trav','bored':r'bor(ed|ing)|dull|tedious|скуч|无聊|sıkıc|chato|aburri|langweil','sick':r'sick|nause|headache|тошн|укач|晕|mide|maread|übel'}
for k,v in cats.items():
    print(k,sum(bool(re.search(v,r['text'],re.I)) for r in h))
