import json,re
r=[json.loads(l) for l in open('/home/claude/gmwork/games/100-her-story/_work/reviews/raw.jsonl')]
B=[x for x in r if x.get('n','').startswith('N')]
p=re.compile(r"traduc|traduz|tradu[çz]|перевод|локализ|русск(ого|ий) язык|субтитр|中文|汉化|漢化|자막|한글|한국어|übersetz|deutsche|sous-titre|en français|español|portugu|legenda|altyazı|Türkçe|Turkish|napis|po polsku|translat|locali[sz]",re.I)
h=[(x,p.search(x['text'])) for x in B]; h=[(x,m) for x,m in h if m]
print(len(h),len(B),sum(1 for x,m in h if x['language']!='english'), sum(1 for x in B if x['language']!='english'))
for x,m in h: print(x['n'],x['language'],'|',x['text'][max(0,m.start()-90):m.end()+80].replace('\n',' '))
