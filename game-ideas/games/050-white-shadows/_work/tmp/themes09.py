import json, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
rows = [json.loads(l) for l in open(r"D:\Omar Games\games\050-white-shadows\_work\reviews\raw.jsonl", encoding="utf-8") if l.strip()]
T = {
 "skip": r"unskippable|cannot skip|can.t skip|skip (the )?(cut|intro|ad|scene)|пропустить|跳过|überspringen|no skip",
 "ads": r"commercial|advert|\bads?\b|реклам|广告|Werbung",
 "eyes": r"blind(ing|ed)|bright (white|light)|eye ?strain|hurt(s)? (my )?eyes|глаза|刺眼|晃眼|dizz|motion sick|Augen",
 "sound": r"footstep|volume|loud|sound (effect|design|bug|loop)|loop(ed|ing)? sound|audio (bug|cut|mix|loop)|звук|音效|声音",
 "options": r"rebind|key ?binding|remap|cloud sav|gamma|fps (cap|limit)|frame ?(rate )?limit|azerty|ultrawide|21:9|graphics? (option|setting)",
 "replay": r"replay|re-?play value|collectib|secrets?\b|second (play|run)|реиграбел|收集",
 "stopped": r"refund|stopped playing|gave up|quit (the game|playing)|uninstall|рефанд|退款",
 "preach": r"preach|heavy.?handed|in your face|on the nose|subtle|pretentious|banal|说教|в лоб",
}
for k, pat in T.items():
    rx = re.compile(pat, re.I)
    for kind in ("negative", "positive"):
        hits = [r for r in rows if r["kind"] == kind and rx.search(r["text"])]
        print("==", k, kind, len(hits), " ".join(r["n"] for r in hits[:60]))
