import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
F=r"D:/Omar Games/games/032-kebab-chefs-restaurant-simulator/_work/reviews/raw.jsonl"
R=[json.loads(l) for l in open(F,encoding="utf-8")]
neg=[r for r in R if r["kind"]=="negative"]; pos=[r for r in R if r["kind"]=="positive"]
def c(pat,rs): return [r for r in rs if re.search(pat,r["text"],re.I)]
sound=r"\bsound|\bsounds\b|\baudio|\bmusic|musik|\bton\b|\btöne|geräusch|sonido|música|musica|\bson\b|bruit|musique|звук|музык|dźwięk|muzyk|\bses\b|sesler|müzik|声音|音乐|音效|音|소리|음악"
for name,pat in [("sound",sound),("cooksim",r"cooking ?sim(ulator)?|кукинг|烹饪模拟器|料理模拟"),("overcooked",r"overcooked|overcooked|分手厨房|胡闹厨房"),("plateup",r"plate ?up"),("tutorial",r"tutorial|tuto|обучен|туториал|教程|教学|öğretici|eğitim|samouczek"),("save",r"\bsaves?\b|saved|saving|savegame|speicher|spielstand|сохран|存档|保存|kayıt|kaydet|sauvegard|zapis|guard")]:
    a=c(pat,neg); b=c(pat,pos)
    print(name,"neg",len(a),"pos",len(b),"total",len(a)+len(b))
