import json,re,sys
rows=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]
rows=[r for r in rows if r['n']]; neg=[r for r in rows if r['n'][0]=='N']; pos=[r for r in rows if r['n'][0]=='P']
use=[r for r in neg if len(re.findall(r'\w',r['text']))>=1]
print(len(neg),len(pos))
def usable(r):
    return True
nums=[int(r['n'][1:]) for r in neg]
u=[r for r in neg if int(r['n'][1:])<=575]
print('neg nums',min(nums),max(nums),'neg<=575',len(u))
print('<1h of 575', sum(1 for r in u if r['hours_then'] is not None and r['hours_then']<1.0),'of 625',sum(1 for r in neg if r['hours_then'] is not None and r['hours_then']<1.0), '<=1', sum(1 for r in u if r['hours_then']<=1.0))
q=[r for r in u if r['hours_then']<1.0]
m=[r['n'] for r in q if re.search(r'mouse|souris|mys[zk]|maus|мыш|鼠标|マウス|trackpad|track pad|touchpad|keyboard|клавиат|clavier|teclado|rat[oó]n|klaw',r['text'],re.I)]
p=[r['n'] for r in q if re.search(r'controller|gamepad|game pad|\bpad\b|manette|геймпад|джойст|手柄|mando|controle\b|xbox|joystick',r['text'],re.I)]
print('mouse',m,'pad',p)
def show(name,rx,w=90):
    print('==',name)
    for r in rows:
        for mm in re.finditer(rx,r['text'],re.I):
            s=max(0,mm.start()-w); print(r['n'],r['language'],r['date'],'|',r['text'][s:mm.end()+w].replace('\n',' ')); break
show('pain',r'(my|your|ur) (hands?|wrists?|fingers?|arms?)\b.{0,25}(hurt|ach|pain|sore|cramp|tired)|(hurt|ach|pain|sore|cramp|strain)\w*.{0,25}(my|your|the|in)?.{0,6}(hands?|wrists?|fingers?|thumbs?)|carpal|arthritis|tendin|RSI\b|手疼|手痛|手酸|手腕|手指(疼|痛|酸)|手抽筋|腱鞘|болят? (рук|пальц|кист)|(рук|пальц|кист)\w* (болят|устал|отвал)|mal (aux|à la|au) (main|doigt|poignet)|d(uele|olor)\w*.{0,15}(mano|dedo|muñeca)|dor.{0,15}(mão|dedo|pulso)|손목|손가락.{0,5}(아프|아파)|handgelenk|指が痛|手が痛|手が疲|手首')
show('swim',r'swim|swam|underwater|shark|плав|акул|游泳|鲨鱼|鯊魚|水中|水里|nad(ar|o|ando)|tibur|tubar|requin|nage|Hai\b|schwimm|サメ|泳|상어|수영|köpek ?balı')
