exec(open("D:/Omar Games/games/061-octodad-dadliest-catch/_work/tmp/find.py", encoding="utf-8").read())
def by(lang, pat, limit=4, width=120):
    c=0
    for r in revs:
        if r["language"]==lang or lang=="*":
            m=re.search(pat, r["text"], re.I)
            if m:
                c+=1
                if c<=limit:
                    t=r["text"]; print(r["n"], r["language"], r["helpful"], "|", t[max(0,m.start()-width):m.end()+width].replace("\n"," "))
    print("  --", lang, pat, c)
by("brazilian", r"escada")
by("portuguese", r"escada")
by("japanese", r"クレジット|エンドロール|スタッフロール")
by("japanese", r"説得力|苦労|ストーリー")
by("schinese", r"爪子|娃娃机|抓娃娃|夹娃娃")
by("tchinese", r"爪子|娃娃机|抓娃娃|夾娃娃")
by("schinese", r"音乐|配乐|BGM")
by("tchinese", r"音樂|配樂")
by("schinese", r"晕|暈|3D眩")
by("tchinese", r"晕|暈")
