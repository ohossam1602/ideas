import re,json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
R=[r for r in R if r.get('n')]
p=re.compile(r'nothing (left |else |more )?(to )?(buy|spend)|(money|coins?|cash|gold)\b.{0,60}(useless|pointless|meaningless|no (use|point|purpose|sense|reason)|nothing|piles?|pile up|accumulat|excess|too much|surplus|mean)|(too much|loads of|tons of|lots of|so much) (money|coins|cash)|swim(ming)? in (cash|money)|run(ning)? out of (things|stuff)|(something|anything|things|stuff) (else )?to (buy|spend)|spend (the |my |your )?(money|coins)|钱.{0,10}(没|溢|多|无用|没用|花不|用不)|錢.{0,10}(沒|溢|多|無用|沒用|花不|用不)|金币.{0,10}(没|溢|多|无用|用不|花不)|金幣.{0,10}(沒|溢|多|無用|用不|花不)|(お金|コイン).{0,10}(余|使い道|意味)|돈.{0,15}(쓸|남|의미|없)|코인.{0,15}(쓸|남)|деньг.{0,30}(некуда|бесполезн|девать)|монет.{0,30}(некуда|бесполезн|девать)|argent.{0,30}(rien|inutile|plus)|geld.{0,30}(nichts|sinnlos|nutzlos|ausgeben)|dinero.{0,30}(nada|inútil|sobra)',re.I)
hits=[]
for r in R:
    t=re.sub(r'\s+',' ',r['text'])
    m=p.search(t)
    if m: hits.append((r['n'],t[max(0,m.start()-30):m.end()+30]))
for n,s in hits: print(n,'|',s)
print('HITS',len(hits),'neg',sum(n.startswith('N') for n,_ in hits))
