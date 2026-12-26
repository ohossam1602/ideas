import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
base=r'D:\Omar Games\games\027-pets-hotel\_work\reviews'
rx=re.compile(r'(?i)\b(ten|zehn|dix|diez|dez) (dollars?|bucks|euros?|reais|pounds)|\b10 ?(dollars?|bucks|usd|€|euros?|\$|zł|£)|(\$|€|£) ?10\b')
n=0
for f in ['raw.jsonl','prologue.jsonl']:
    for i,l in enumerate(open(base+'\\'+f,encoding='utf-8')):
        r=json.loads(l)
        for m in rx.finditer(r['text']):
            n+=1
            print(f[:3],r.get('n',i),'|',r['text'][max(0,m.start()-80):m.end()+60].replace('\n',' '))
print('hits',n)
