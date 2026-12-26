import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
def s(n,rx=None,w=170):
    r=rows.get(n)
    if not r: print(n,'MISSING'); return
    t=r['text'].replace('\n',' / ')
    m=re.search(rx,t,re.I) if rx else None
    i=m.start() if m else 0
    print(n,'|',t[max(0,i-w):i+w],'' if m or not rx else '  <<NO HIT>>')
s('P324','health|leben|lebens'); s('P63','goddamn|blue'); s('P980',None,300); s('P928','plan|grundriss|überschaubar|haus'); s('N31','repercussion'); s('N171','die|kill|tod|стра|умер',120); s('P758','slot|save')
s('P150','mate|argentin'); s('P754','connect|entit'); s('P171','bridge|connection|maxwell'); s('P95','pooper'); s('P54','audio'); s('P914','catchy'); s('P974','credit'); s('N151','door'); s('N165','spam'); s('N428',None,200); s('N436',None,200); s('P591','голос|озвуч'); s('P665','голос|озвуч'); s('N375','autosave'); s('N441','drag'); s('N433','двер'); s('N108',None,250); s('P707','menu|link|dlc'); s('N5','bright|gamma|dark'); s('N59','亮|亮度|bright'); s('P734','bright'); s('N361','Dark and'); s('P247','flash'); s('N125','flash'); s('N440','jump|wish'); s('N178','русск|субтит'); s('P80','eye|vision|adhd|attention'); s('N427','100'); s('P30','optimi')
