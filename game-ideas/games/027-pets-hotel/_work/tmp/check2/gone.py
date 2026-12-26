import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
rx=re.compile(r'(?i)forget|forgot|remember|only once|shown once|disappear|memor|vergess|vergiss|merken|nur einmal|olvid|memoriz|esquec|lembrar|oubli|souven|забы|запом|один раз|пропада|исчез|zapomn|pami[eę]ta|忘|记不住|記不|只显示|一遍|忘れ|覚え|까먹|잊|기억|unut')
call=re.compile(r'(?i)phone|call|ring|name|book|regist|telefon|anruf|llama|nombre|ligaç|téléphone|appel|nom|телефон|звон|имя|记|电话|名|予約|電話|전화|이름')
for f in ['raw.jsonl','prologue.jsonl']:
    for i,l in enumerate(open(r'D:\Omar Games\games\027-pets-hotel\_work\reviews'+'\\'+f,encoding='utf-8')):
        r=json.loads(l); t=r['text']
        for m in rx.finditer(t):
            ctx=t[max(0,m.start()-90):m.end()+90]
            if call.search(ctx):
                print(f[:3],r.get('n',i),r.get('language','')[:4],'|',ctx.replace('\n',' ')); break
