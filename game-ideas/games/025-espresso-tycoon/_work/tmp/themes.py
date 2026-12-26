import json,re
rows=[json.loads(l) for l in open('D:/Omar Games/games/025-espresso-tycoon/_work/reviews/raw.jsonl',encoding='utf-8')]
T={
'bore':r'boring|repeti|monoton|shallow|bored|dull|无聊|重复|没意思|枯燥|単調|飽き|退屈|지루|반복|скучн|однообраз|надое|langweil|eintönig|nud|sıkıcı|aburrid|chato|ennuy|répétit',
'ai':r'\bAI\b|A\.I\.|人工智能|AI语音|AI配音|AI生成|нейро|\bИИ\b|인공지능|KI[- ]',
'perf':r'crash|freez|\blag|\bfps\b|performance|optimi[sz]|black screen|white screen|stutter|闪退|卡顿|优化|黑屏|白屏|вылет|тормоз|зависа|Absturz|ruckel|クラッシュ|최적화|튕',
'uncanny':r'uncanny|stiff|creepy|janky|ugly|僵硬|恐怖|不自然|дерев|крив|hässlich|brzyd',
'control':r'control|camera|wasd|interface|\bUI\b|clunky|操作|视角|镜头|界面|управлен|камер|интерфейс|Steuerung|Kamera|조작|카메라',
'price':r'price|expensive|not worth|overpriced|价格|太贵|不值|цен[аы]|дорог|Preis|teuer|가격|値段',
'wage':r'salar|wage|pay rise|raise|工资|薪|зарплат|Gehalt|Lohn|월급|급여|給料',
'absurd':r'mayo|absurd|ridiculous|weird|unrealistic|蛋黄酱|离谱|奇怪|майонез|странн',
'tokyo':r'tokyo|东京|токио|Tokio|도쿄',
'grind':r'achievement|grind|成就|достижени|Errungenschaft|업적|実績',
'chore':r'click|micromanag|restock|refill|order (supplies|ingredients)|补货|点击|заказыва|Nachbestell',
}
for k,p in T.items():
    for kind in ('N','P'):
        h=[r for r in rows if (r.get('n') or '').startswith(kind) and re.search(p,r.get('text') or '',re.I)]
        top=sorted(h,key=lambda r:-(r.get('helpful') or 0))[:4]
        print(k,kind,len(h),'helpful',sum(r.get('helpful') or 0 for r in h),'top',[(r['n'],r.get('helpful')) for r in top])
