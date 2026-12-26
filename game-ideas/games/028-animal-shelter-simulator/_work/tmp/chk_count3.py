import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv=[json.loads(l) for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
def c(name,pat,kind):
    r=re.compile(pat,re.I)
    h=[d for d in rv if d['kind']==kind and r.search(d['text'])]
    print(f'{name} [{kind}] {len(h)}')
    return h
lag=r'\blag|fps\b|frame ?(rate|drop)|stutter|freez|crash|loading|load times|ruckel|absturz|abstürz|laggt|зависа|лага|вылет|тормоз|卡顿|闪退|很卡|卡死|掉帧|버벅|렉|튕|zacina|zawiesz|crash|plant\w+|rame\b|ralenti|donuyor|kasıyor|kasma|travad|travament|se cierra|lagueo'
bug=r'\bbug|glitch|broke|crash|corrupt|stuck|softlock|soft lock|\blag|freez|баг|глюк|вылет|сломан|ошиб|BUG|错误|闪退|卡|버그|błąd|błęd|bł\u0119d|hata\b|fehler|erreur|error|absturz|buga|bugue|bugada|falla'
for k in ['negative','positive']:
    c('lag/crash/freeze',lag,k)
    c('bugs incl lag',bug,k)
rep=r'repetit|boring|bored|monoton|same (thing|things|tasks?) (over|again)|over and over|tedious|langweilig|immer (das )?gleich|однообраз|скучн|надоед|重复|无聊|単調|반복|지루|nudn|powtarza|nudzi|répétitif|ennuy|repetitiv|aburrid|chato|enjoat|sıkıcı|tekrar'
c('repetitive',rep,'negative'); c('repetitive',rep,'positive')
calm=r'relax|calm|chill|cozy|cosy|sooth|peaceful|entspann|beruhig|расслаб|спокой|放松|解压|治愈|癒|힐링|relaks|odpręż|détend|relaj|tranquil|relaxante|rahatla'
c('calm',calm,'positive')
people=r'no (other )?(people|humans|npcs?)|no one|nobody|without people|keine menschen|людей|没有人|no people|npc'
c('no people',people,'negative'); c('no people',people,'positive')
taken=r'taken away|took .{0,30}away|removed (from|the)|weggenommen|забрали|被带走|带走|abgeholt|zabran'
c('taken away',taken,'negative'); c('taken away',taken,'positive')
seq=r'animal shelter 2|shelter 2\b|sequel|\b2nd game|second game|part 2|teil 2|вторая часть|второй части|第二部|2편|续作|dwójk|druga część|suite\b'
h=c('sequel',seq,'negative')
import collections
print('  sequel negatives by year',sorted(collections.Counter(d['date'][:4] for d in h).items()))
dizz=r'motion ?sick|dizz|nause|head ?ache|schwindel|übel|тошнит|укачива|晕|멀미|kręci|mal de|mareo|enjôo|mide bulan'
for k in ['negative','positive']:
    h=c('dizziness',dizz,k)
    print('   ',[d['n'] for d in h])
