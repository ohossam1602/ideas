import json,re
rows=[json.loads(l) for l in open('/home/user/gmwork/games/040-little-nightmares-ii/_work/reviews/raw.jsonl',encoding='utf-8')]
man=open('/home/user/gmwork/games/040-little-nightmares-ii/09-what-players-disliked.md').read()
para=[l for l in man.split('\n') if l.startswith('(Counted again')][0]
known=set(re.findall(r'[NP]\d+',para))
rx=re.compile(r"钥匙|玩偶|玩具熊|小熊|泰迪|棋(子|帽|头|盘)|保险丝|灯泡|电池|把手|曲柄|摇柄|遥控|电梯|锤子.{0,20}(没|消失|不见)|道具.{0,20}(没|消失|不见|不刷|刷不)|teddy|stuffed|\bkey\b.{0,80}(spawn|missing|bug|disappear|glitch)|fuse|crank|chess|elevator|\blift\b|remote|(item|object|piece)s?.{0,60}(spawn|missing|disappear|glitch|vanish|invisible)|ключ|предохранител|шахмат|лифт|пульт|предмет.{0,40}(исчез|пропа|не появ)|クランク|ヒューズ|鍵|엘리베이터|열쇠|Schlüssel|Sicherung|Aufzug|ascensor|elevador|llave|chave|clé\b|ascenseur|anahtar",re.I)
bug=re.compile(r"bug|glitch|spawn|missing|消失|没刷|刷不|不刷|不见|卡关|卡死|恶性|失灵|баг|исчез|пропа|stuck|broken|バグ|버그|fehler|hata|erreur|disappear|invisible",re.I)
n=0
for r in rows:
    if r['n'] in known or not r['n']: continue
    t=' '.join(r['text'].split())
    for m in rx.finditer(t):
        seg=t[max(0,m.start()-60):m.end()+60]
        if bug.search(seg):
            n+=1; print(r['n'],r['date'][:7],'|',seg); break
print(n)
