import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n')]
T={
'bugs/stuck':r'\bbugs?\b|buggy|glitch|soft-?lock|crash|stuck|freez|frozen|broken|unplayable|fehler|absturz|abstürz|hängt|kaputt|баг|вылет|завис|застр|залип|bug(s|ué|gé)|bloqu|plant(e|é)|trava|卡死|卡住|卡在|闪退|閃退|崩溃|崩潰|恶性|死机|卡bug|버그|오류|튕|멈|バグ|フリーズ|不具合',
'controls/screens':r'\bcontrols?\b|keybind|key ?bind|keyboard|\bmouse\b|\bui\b|interface|gamepad|controller|clunky|steuerung|tastatur|bedienung|управлени|интерфейс|клавиатур|geymp|contrôle|manette|clavier|ergonom|controle|teclado|操作|按键|按鍵|手柄|键盘|鍵盘|界面|介面|交互|조작|키보드|패드|인터페이스|操作性|コントローラ|キーボード',
'tutorial/guidance':r'tutorial|тутор|обучени|tutoriel|didacti|教程|教学|教學|引导|引導|指引|튜토리얼|チュートリアル|explain|unclear|vague|erklär|설명|説明|непонятн',
'dull/slow/repeats':r'repetit|boring|bored|\bdull\b|tedious|monoton|grind|langweil|eintönig|скучн|однообраз|рутин|ennuy|répétit|lassant|repetitiv|chato|cansativ|aburrid|无聊|無聊|枯燥|重复|重複|单调|乏味|腻|지루|노가다|반복|질리|飽き|単調|作業感|too slow|so slow|太慢|繁琐|繁瑣',
'stress/like work':r'stress|hectic|time pressure|overwhelm|feels like (work|a job)|chore|zeitdruck|hektik|arbeit|стресс|работ|estres|手忙脚乱|时间不够|來不及|来不及|紧张|压力|上班|班味|坐牢|累|일하는|노동|힘들|스트레스|忙し|仕事|疲れ',
'prep vanishes':r'(prep|prepared|mise|food|ingredients|inventory)\b.{0,50}(disappear|vanish|\bgone\b|\blost\b|\blose\b|\bloose\b|\bdelete|wiped|\bwipes?\b)|(disappear|vanish|\bgone\b|\blose\b|\bloose\b|\bwiped|\bempty).{0,50}\b(prep|open|opening|inventory)\b|verschwind|исчез|пропада|пропал|disparai|disparaî|desaparec|消失|没了|沒了|清空|归零|不见了|사라|消え|なくなっ',
'abandoned':r'abandon|no (more |longer |new |further )?(update|support|patch)|never (been )?(fixed|patched|updated)|not be patched|不更新|停更|弃坑|棄坑|烂尾|跑路|没有更新|沒更新|放棄|заброш|забро|forgotten by|dead game',
'wide screen':r'ultra-?\s?wide|21:9|32:9|3440|5120|带鱼屏|widescreen|wide screen|широкоформат|DQHD',
'empty/late game':r'late.?game|end.?game|后期|後期|empty|ghost town|пуст|зал ',
}
N=[r for r in rows if r['n'][0]=='N']
B=[('under 2 h',0,2),('2 to 10 h',2,10),('10 to 40 h',10,40),('over 40 h',40,1e9)]
print('negative reviews by hours:',[(b[0],sum(b[1]<=r['hours_then']<b[2] for r in N)) for b in B], 'refunded',sum(r['refunded'] for r in N))
print(f"{'topic':22s}"+''.join(f"{b[0]:>14s}" for b in B)+f"{'refunded':>14s}")
ref=[r for r in N if r['refunded']]
for k,p in T.items():
    rx=re.compile(p,re.I); out=[]
    for b in B:
        g=[r for r in N if b[1]<=r['hours_then']<b[2]]; c=sum(bool(rx.search(r['text'])) for r in g); out.append(f"{c:4d} ({c*100/len(g):3.0f}%)")
    c=sum(bool(rx.search(r['text'])) for r in ref); out.append(f"{c:4d} ({c*100/len(ref):3.0f}%)")
    print(f"{k:22s}"+''.join(f"{o:>14s}" for o in out))
P=[r for r in rows if r['n'][0]=='P']
import statistics
print('median hours N',statistics.median(r['hours_then'] for r in N),'P',statistics.median(r['hours_then'] for r in P))
print('N total hours>100:',sum(r['hours_then']>=100 for r in N),' P>=100:',sum(r['hours_then']>=100 for r in P))
top=sorted(rows,key=lambda r:-r['helpful'])[:40]
for r in top: print(r['n'],r['helpful'],round(r['hours_then']),r['language'][:4],r['date'][:7],re.sub(r'\s+',' ',r['text'])[:90])
