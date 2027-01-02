import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
P=r'(no|without|lack\w*|missing|add|need\w*|can.?t|cannot|any sort of|option to|there.s no|wish).{0,30}(manual\w*|quick|own|free\w*)?.{0,12}sav(e|es|ing)\b|manual.{0,8}sav|quick.?sav|save.{0,12}(anywhere|anytime|whenever|manual)|(手动|主动|随时|自由|中途|自己|无法|不能|没法|没有|不可以).{0,5}(存档|保存|存盘)|(存档|保存)(点)?.{0,4}(不能|无法|没有)|(手動|任意|好きな).{0,6}セーブ|セーブ.{0,8}(でき|ない)|(нет|нельзя|невозможно|ручн\w*|быстр\w*).{0,20}(сохран|сейв)|(сохран|сейв)\w*.{0,15}(нет|нельзя|невозможно|вручную)|(nicht|kein\w*|manuell).{0,20}speicher|speicher.{0,20}(nicht|manuell)|(kayd|kayıt|save).{0,25}(yok|edemi|alam|manuel)|(guardar?|guardado|salvar).{0,20}(manual|no )|no.{0,15}(guardar|salvar)|sauvegard\w*.{0,15}(manuel|imposs)|(수동|직접).{0,5}(저장|세이브)|ręczn\w*.{0,10}zapis|zapis\w*.{0,15}(ręczn|nie)'
n=0
for l in open(sys.argv[1],encoding='utf-8'):
    r=json.loads(l)
    if r['kind']!='negative': continue
    t=' '.join(r['text'].split())
    ms=list(re.finditer(P,t,re.I))
    if ms:
        n+=1; m=ms[0]
        print(r['n'],r['date'][:7],'|'.join(t[max(0,m.start()-50):m.end()+50] for m in ms[:2]))
print(n)
