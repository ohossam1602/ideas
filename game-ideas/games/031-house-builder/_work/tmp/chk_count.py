import json, re, io, sys
out = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
rows = [json.loads(l) for l in open(r"D:/Omar Games/games/031-house-builder/_work/reviews/raw.jsonl", encoding="utf-8")]
def text_ok(t):
    return len(re.findall(r"\w", t)) >= 8
pats = {
 "calm": r"stress|unwind|wind down|no time|pressure|quiet|mind off|abschalt|herunterkommen|chillig|sin prisa|sem pressa|no rush|take your time|own pace|寧|安静|静|잔잔|relax|chill|calm|\bzen\b|therap|cozy|cosy|comfy|peaceful|sooth|entspann|beruhig|gem[uü]tlich|расслаб|релакс|успокаив|спокойн|медитат|relaks|odpr[ęe]ż|uspokaj|d[ée]tent|apais|relaja|relaxa|tranquil|解压|解壓|放松|放鬆|悠闲|休闲|癒|힐링|편안|rahatla|sakin|meditat|rilass",
 "crane": r"crane|\bkran|grue|żuraw|dźwig|кран|grúa|gru\b|guindaste|吊车|起重机|吊機|クレーン|크레인|vinç",
 "bugs": r"bug|glitch|broken|crash|flying|flies|flew|fly (away|off)|disappear|vanish|despawn|stuck|fall(s|ing)? through|fell through|clip|freez|buggy|janky|unplayable|Fehler|abst[uü]rz|verschwind|fliegen|hängen|баг|вылет|пропада|улета|застрев|b[łl][ęe]d|znika|zacin|wylatu|disparai|disparu|plant|fehl|falha|some(m)? (no|pelo)|errores|fallos|se cuelga|desaparec|atasca|卡|崩|消失|飞|버그|튕|사라|hata|kayboluyor|buglar|çök",
 "variety": r"variety|different (houses|types|kinds|styles|building|techniques|tools|locations)|various (houses|types|kinds|styles|building|techniques|tools|locations)|each (house|level|map|building) (is|has|feels) (different|unique|new)|diverse|abwechsl|vielfalt|verschiedene|разнообраз|разные|różn|variété|différent|varied|variedad|diferentes|variedade|多样|各种|不同|다양|çeşit",
}
neg = [r for r in rows if r["kind"] == "negative" and text_ok(r["text"])]
pos = [r for r in rows if r["kind"] == "positive" and text_ok(r["text"])]
out.write("neg texts %d pos texts %d\n" % (len(neg), len(pos)))
for k, p in pats.items():
    rx = re.compile(p, re.I)
    a = sum(1 for r in neg if rx.search(r["text"]))
    b = sum(1 for r in pos if rx.search(r["text"]))
    out.write("%s: neg %d (%.0f%%)  pos %d (%.0f%%)\n" % (k, a, 100.0 * a / len(neg), b, 100.0 * b / len(pos)))
out.flush()
