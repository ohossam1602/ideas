import json,re,sys
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf8')]
T={
'team':r"four people|4 people|\w+ (devs|developers) (team|made)|team of|small team|solo dev|one (man|dev|person)|two (devs|people|brothers)|команд\w+ (из|разраб)|\d人(团队|開発)|kleines Team|petite équipe",
'console':r"\b(ps4|ps5|playstation|switch ?2|series (x|s))\b",
'water':r"\bswim|snorkel|diving|\bdive\b|scuba|life ?(vest|jacket)|float(ing|s)? (in|on|suit|ring)|плава|游泳|schwimm|nager|nadar|泳|수영|yüz(me|ü)|潜水|taucher",
'plane':r"\bplanes?\b|airplane|aeroplane|Flugzeug|\bavi(on|ão|ón)\w*|самол[её]т|飞机|飛行機|飛機|비행기|uçak|\bjets?\b(?! ?(ski|pack))",
'cave':r"\bcaves?\b|пещер|洞穴|山洞|Höhle|grotte|cueva|caverna|洞窟|동굴|mağara",
'haunted':r"haunt|spukh|призрак|привид|闹鬼|鬼屋|幽霊|お化け|유령|hayalet|manoir|mansão assomb|\bghost",
'detective':r"detecti|detektiv|детектив|侦探|偵探|探偵|탐정|dedektif|détective|\bbuck\b|\bbiff\b",
'sandwich':r"sandwich|sándwich|сэндвич|бутерброд|三明治|サンド|desert island|deserted island|einsame insel",
'glasses':r"(?<!sun)glasses|brille|очк[иа]\b|眼镜|眼鏡|lunettes|gafas|óculos|メガネ|めがね|안경|gözlük|observator|telescop|teleskop|телескоп|天文",
'crab':r"\bcrabs?\b|krabbe|краб|螃蟹|crabe|cangrejo|caranguejo|カニ|蟹",
'ending':r"final (mission|boss|quest)|last (mission|quest|boss|battle)|\bending\b|\bboss\b|endboss|结局|結局|концовк|финал|エンディング|crystal|kristall?|кристал|水晶|cristal",
'barrel':r"barrel|toxic|\bfass\b|fässer|бочк|桶|barril|tonneau|varil|ドラム缶",
'housing':r"log cabin|\bcabin|chalet|farm ?house|jungle hut|mansion|villa|tree ?house|особняк|别墅|豪宅|豪邸|manoir|mansión|mansão",
'potion':r"potion|\bspells?\b|зель|药水|魔药|zaubertr|poción|poção|ポーション|\bwizard|zauberer|волшебник|巫师|法师",
'mayor':r"mayor\b|bürgermeister|\bмэр|市长|市長|\bmaire\b|alcalde|prefeito|belediye",
}
sel=sys.argv[1:] or list(T)
for k in sel:
    p=re.compile(T[k],re.I); n=0
    print('#####',k)
    for d in R:
        t=' '.join(d['text'].split())
        last=-300; out=[]
        for m in p.finditer(t):
            if m.start()-last<170: continue
            last=m.start(); out.append(t[max(0,m.start()-90):m.end()+110])
        if out:
            n+=1; print(f"[{d['n']}] "+' ‖ '.join(out[:3]))
    print('  hits',n)
