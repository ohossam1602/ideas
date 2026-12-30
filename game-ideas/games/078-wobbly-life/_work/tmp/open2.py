import json,re,sys
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf8')]
T={
'controls':r"left stick|right stick|\bL[123]\b|\bR[123]\b|\b(LB|RB|LT|RT)\b|[xyab] button|button [xyab]\b|press(ing|es)? [a-z]\b|\"[a-z]\" key|\b[a-z] key\b|d-?pad|space ?bar|leertaste|пробел|空格|空白键|shift|\btab\b|左键|右键|摇杆|键|ボタン|スティック|キー|Taste|touche|tecla|кнопк|клавиш|버튼|tuş",
'emote':r"emote|emoji|gest(e|ure)|жест|эмоц|表情|动作轮|エモート",
'prices':r"\$ ?\d|\d ?\$|\d (dollars?|bucks|wobbl)|\d块|\d ?долл|\d ?wobbly|\d+ ?元|\d+k\b",
'scientist':r"scientist|science|wissenschaft|учен[ыо]|科学|laborator|\blabor\b|\blab\b|лаборатор|实验室|研究所|ラボ|연구",
'bank':r"\bbank\b|\bbank(ing)? (rob|heist|quest|mission)|heist|unheist|raub|банк|银行|銀行|banque|\bbanco\b|은행",
'dream':r"dream (castle|world|kingdom|land|quest)|sleep king|traumschloss|traum(welt|land)|сон\b|梦境|梦|夢|rêve|sueño|sonho|꿈|rüya",
'piece':r"artifact|artefa[kc]t|артефакт|文物|古董|遺物|유물|reperto|artefato|museum|музей|博物|museo|musée|museu|박물관|müze",
'bobble':r"bobble|peats|professor|\bcow\b|\bcows\b|\bkuh\b|коров|奶牛|\bвaca\b|vache|weather station|wetterstation",
'cfg':r"rebind|remap|key ?bind|tastenbeleg|belegung|настройк\w+ управ|переназнач|改键|键位|キーコンフィグ",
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
