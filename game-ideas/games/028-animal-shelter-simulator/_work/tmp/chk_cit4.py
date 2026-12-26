import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv={}
for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rv[d['n']]=d
def show(n,pat=None,w=160,head=0):
    d=rv[n];t=d['text']
    print('==',n,d['date'],d['language'],len(t))
    if head: print(t[:head].replace('\n',' '))
    if pat:
        ms=list(re.finditer(pat,t,re.I))[:3]
        if not ms: print('   no match for',pat)
        for m in ms: print('  ..',t[max(0,m.start()-w):m.end()+w].replace('\n',' '))
show('P30',head=900)
show('P245',r'two|2 (customers|people)|per ad',120)
show('P20',r'2명|두 명|두명|2 ?명|분양.{0,30}(2|두)',200)
show('N286',r'chin|chinois|langue|traduct|texte',150,head=300)
show('P40',r'chin|中文|汉|翻译|语',120,head=200)
show('P202',r'中文|汉化|翻译|BUG',150)
show('P394',r'中文|汉化|翻译',150)
