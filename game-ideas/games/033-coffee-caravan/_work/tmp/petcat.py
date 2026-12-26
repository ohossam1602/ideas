import re,json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
R=[r for r in R if r.get('n')]
cat=re.compile(r'\bcats?\b|kitt(y|ies|en)|\bneko|猫|貓|ねこ|ネコ|고양이|\bкот(а|ы|ик|ов|иков|ики)?\b|кош(ка|ки|ек|ечк)|\bchats?\b|katze|kätzchen|\bgat(o|os|a|as|ito|itos)\b|\bkedi|kočk|kočič|\bkot(y|a|ów|ki|ek)\b',re.I)
pet=re.compile(r'pet(ting)? (the |a |those |these )?(dog|pup|doggo|animal)|(dogs?|pupp(y|ies)|doggos?).{0,25}\bpet(ted)?\b|able to pet|can.?t pet|摸.{0,4}(狗|猫)|(狗|猫).{0,6}摸|撸(狗|猫)|なで|撫で|쓰다듬|caress|acarici|streicheln|погладить|гладить',re.I)
a=set();b=set()
for r in R:
    t=re.sub(r'\s+',' ',r['text'])
    for pat,s,lab in ((cat,a,'CAT'),(pet,b,'PET')):
        m=pat.search(t)
        if m:
            s.add(r['n']); print(lab,r['n'],'|',t[max(0,m.start()-45):m.end()+45])
print('cats',len(a),'pet',len(b),'union',len(a|b))
