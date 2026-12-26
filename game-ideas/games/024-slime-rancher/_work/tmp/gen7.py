import glob
base = "D:/Omar Games/games/024-slime-rancher/"
for f in glob.glob(base + "_work/pages/*wikiwiki*"):
    t = open(f, encoding="utf-8").read()
    if "ドリル | LITE | 10 | 6" in t:
        break
rows = [l for l in t.splitlines() if l.startswith("|")]
hdr = [r for r in rows if r.startswith("| 型 | 階級 | ピンク")][0]
cols = [c.strip() for c in hdr.strip("|").split("|")]
MAT = ["pink", "rock", "tabby", "phosphor", "rad", "boom", "honey", "puddle", "crystal", "hunter", "quantum", "fire",
       "dervish", "tangle", "mosaic", "saber", "gold", "Jellystone", "Slime Fossil", "Strange Diamond", "Indigonium",
       "Glass Shard", "Primordy Oil", "Spiral Steam", "Lava Dust", "Deep Brine", "Silky Sand", "Buzz Wax", "Hexacomb",
       "Royal Jelly", "Wild Honey", "Pepper Jam", "Manifold Cube"]
i = rows.index(hdr)
rec = {}
order = []
for r in rows[i + 1:]:
    c = [x.strip() for x in r[1:].split("|")]
    c += [""] * (35 - len(c))
    plorts, mats = [], []
    for k in range(2, 35):
        if c[k]:
            n = c[k]
            (plorts if k - 2 < 17 else mats).append("%s %s" % (n, MAT[k - 2]))
    s = ", ".join(plorts) + ((" plorts; " if plorts else "") + ", ".join(mats) if mats else " plorts")
    key = (c[0], c[1])
    if key in rec:
        key = (c[0], c[1] + "#2")
    rec[key] = s
    order.append(key)
j = [k for k, r in enumerate(rows) if r.startswith("| 種類 | 型 | 階級")][0]
plan = {}
for r in rows[j + 1:i]:
    c = [x.strip() for x in r[1:].split("|")]
    key = (c[1], c[2])
    if key in plan:
        key = (c[1], c[2] + "#2")
    plan[key] = c[3]

def P(key):
    v = plan.get(key)
    if v is None:
        return "?"
    if v.startswith("NB("):
        return "{:,} NB".format(int(v[3:-1]))
    if v.startswith("7Z("):
        return "club rank " + v[3:-1]
    if v.startswith("バグレポート("):
        return v.split("(")[1][:-1] + " bug reports"
    if v == "ポッド":
        return "treasure pod"
    if v == "初期":
        return "free from the start"
    return v

def R(key):
    return rec[key]

L = []
w = L.append
w("## 7. Slime Science\n")
w("**Materials** (wiki): Pump: Primordy Oil, Spiral Steam, Lava Dust; Apiary: Buzz Wax, Hexacomb, Royal Jelly; Drill: Jellystone, Slime Fossil, Strange Diamond (each line: common, uncommon, rare). Zone ones: Deep Brine, Wild Honey, Indigonium, Silky Sand, Pepper Jam, Glass Shard. Manifold Cube only for 20 bug reports.\n")
w("**130 gadgets** in five tabs: 12 extractors, 18 utilities, 24 warp tech, 58 decorations, 18 curios (JP wiki, gadget materials page changed 2022-06-12; numbers below are copied from it by script). A plan is bought once, then each gadget costs its parts: the plorts go from the refinery, the materials from extractors. When the Lab came in 2016 there were \"over 45\" gadgets (patch 0.4.0). English names follow the guides (TheGamer, Almar); \"(translated)\" marks a name we only have in Japanese.\n")
w("### Extractors (12)\n")
w("They work 12 game hours a turn and break after a few turns (01, section 10).\n")
w("| Extractor | Plan | Parts |\n|---|---|---|")
for en, key in [("Novice Drill", ("ドリル", "LITE")), ("Novice Pump", ("ポンプ", "LITE")), ("Novice Apiary", ("養蜂マシン", "LITE")),
                ("Advanced Drill", ("ドリル", "PRO")), ("Advanced Pump", ("ポンプ", "PRO")), ("Advanced Apiary", ("養蜂マシン", "PRO")),
                ("Master Drill", ("ドリル", "EX")), ("Master Pump", ("ポンプ", "EX")), ("Master Apiary", ("養蜂マシン", "EX")),
                ("Titan Drill", ("ドリル", "チタン")), ("Abyssal Pump", ("ポンプ", "アビス")), ("Royal Apiary", ("養蜂マシン", "ロイヤル"))]:
    w("| %s | %s | %s |" % (en, P(key), R(key)))
w("\n### Utilities (18)\n")
w("| Gadget | What it does (Almar; TheGamer; wiki) | Plan | Parts |\n|---|---|---|---|")
for en, what, key in [
    ("Drone", "one job: target, source, destination", ("ドローン", "--")),
    ("Advanced Drone", "two jobs", ("ドローン", "PRO")),
    ("Med Station", "heals you, takes energy", ("メディカルステーション", "--")),
    ("Hydro Turret", "shoots water at tarrs", ("ハイドロタレット", "--")),
    ("Super Hydro Turret", "the same with double water", ("ハイドロタレット", "スーパー")),
    ("Taming Bell", "calms ferals within 25 units", ("やすらぎのベル", "--")),
    ("Spring Pad", "throws you into the air", ("スプリングパッド", "--")),
    ("Potted Tactus", "what you shoot at it sticks", ("タボテンの鉢植え", "--")),
    ("Novice Gordo Snare", "bait it, sleep, find a gordo", ("ゴルドトラップ", "--")),
    ("Advanced Gordo Snare", "a better snare", ("ゴルドトラップ", "PRO")),
    ("Master Gordo Snare", "takes only gordos whose favourite is the bait, else a pink one", ("ゴルドトラップ", "EX")),
    ("Chicken Cloner", "half the time two hens, half the time none (**not for ours**: a coin flip with your stock; use a slow, sure copy)", ("ニワトリクローン製造機", "--")),
    ("Portable Water Tap", "a water source anywhere, works at once", ("ポータブルふん水", "--")),
    ("Portable Scareslime", "keeps slimes away from a spot", ("ポータブルかかし", "--")),
    ("Dash Pad", "sprint without energy for 10 seconds", ("ダッシュパッド", "--")),
    ("Fruit Slime Bait", "draws fruit eaters", ("スライムのエサ", "フルーツ味")),
    ("Veggie Slime Bait", "draws vegetable eaters", ("スライムのエサ", "ベジ味")),
    ("Meat Slime Bait", "draws meat eaters", ("スライムのエサ", "ミート味"))]:
    w("| %s | %s | %s | %s |" % (en, what, P(key), R(key)))
w("\n### Warp tech (24)\n")
w("A teleporter is built as a pair and takes only the player; a warp depot moves things between two points without using a plot.\n")
w("| Colour | Teleporter pair: plan | parts | Warp depot: plan | parts |\n|---|---|---|---|---|")
for en, jp in [("Pink", "ピンク"), ("Blue", "ブルー"), ("Grey", "グレー"), ("Violet", "バイオレット"), ("Green", "グリーン"), ("Red", "レッド"),
               ("Amber", "アンバー"), ("Berry", "ベリー"), ("Cocoa", "ココア"), ("Butterscotch", "バタースコッチ"), ("Gold", "ゴールド")]:
    a, b = ("テレポーター", jp), ("ワープデポ", jp)
    w("| %s | %s | %s | %s | %s |" % (en, P(a), R(a), P(b), R(b)))
w("\n| Link | What it does | Plan | Parts |\n|---|---|---|---|")
for en, what, key in [("Refinery Link", "puts things into the refinery from afar; drones can use it", ("精製リンク", "--")),
                      ("Market Link", "sells into the market from afar; drones can use it", ("マーケットリンク", "--"))]:
    w("| %s | %s | %s | %s |" % (en, what, P(key), R(key)))
w("\n### Curios (18)\n")
w("| Curio | What it is | Plan | Parts |\n|---|---|---|---|")
for en, what, key in [
    ("Slimeball Hoop", "shoot a slime through it: 59-second game", ("スライムボール用ゴール", "--")),
    ("Slime Stage", "a pedestal that shows one slime, tarr too", ("No.1スライムステージ", "--")),
    ("Echo Net", "makes echoes, placed in the Ancient Ruins", ("エコーネット", "--"))]:
    w("| %s | %s | %s | %s |" % (en, what, P(key), R(key)))
for en, key in [("Handlebar", "ヒゲ"), ("Shady", "サングラス"), ("bow tie (translated)", "蝶ネクタイ"), ("googly eyes (translated)", "キョロちゃん"),
                ("Serious", "まじめくん"), ("Smart", "ガリ勉くん"), ("Cute", "キュート"), ("Royal", "ロイヤル"), ("Dandy", "ダンディ"),
                ("Scuba", "スキューバ"), ("Party", "パーティー"), ("Piratey", "パイレーツ"), ("Heroic", "ヒーロー"), ("Galactic", "ギャラクシー")]:
    k = ("ファッションポッド", key)
    w("| %s fashion pod | a slime shot with it wears it | %s | %s |" % (en, P(k), R(k)))
k = ("ファッションポッド", "リムーバー")
w("| Fashion Remover | takes a fashion off again | %s | %s |" % (P(k), R(k)))
w("\n### Decorations (58): 11 slime lamps and 47 things for the gadget sites\n")
w("| Slime lamp | Plan | Parts |\n|---|---|---|")
for en, jp in [("Pink", "ピンク"), ("Blue", "ブルー"), ("Grey", "グレー"), ("Violet", "バイオレット"), ("Green", "グリーン"), ("Red", "レッド"),
               ("Amber", "アンバー"), ("Berry", "ベリー"), ("Cocoa", "ココア"), ("Butterscotch", "バタースコッチ"), ("Gold", "ゴールド")]:
    k = ("スライムランプ", jp)
    w("| %s | %s | %s |" % (en, P(k), R(k)))
w("\n| Look of | Decoration | Parts (every plan from a treasure pod) |\n|---|---|---|")
DEC = {
    "ドライリーフ": ("Dry Reef", [("海面樹 L", "Sponge Tree"), ("サンゴの柱 ピンク", "Pink Coral Columns"), ("草むら サンゴ草", "Coral Grass Patch")]),
    "ドライリーフ_海面樹": ("Dry Reef", [("海面樹 S", "Sponge Shrub")]),
    "モスブランケット": ("Moss Blanket", [("こけむした木", "Mossy Tree"), ("こけむした木の切株", "Mossy Tree Stump"), ("ホタルツクシ", "Glow Cones"), ("草むら 花", "Wildflower Patch"), ("巨大キノコ", "Jumbo Shroom")]),
    "インディゴ採石場": ("Indigo Quarry", [("草むら ミンティ", "Minty Grass Patch"), ("サンゴの柱 ブルー", "Blue Coral Columns"), ("ヘキシウムの巨岩", "Hexium Formation"), ("クリスタルのかたまり", "Crystal Cluster"), ("草むら ファイアフラワー", "Fireflower Patch")]),
    "古代遺跡": ("Ancient Ruins", [("陽光樹", "Sunburst Tree"), ("草むら 古代遺跡", "Verdant Grass Patch"), ("草むら スターフラワー", "Star Flower Patch"), ("遺跡の柱", "Ruined Pillar"), ("ライトスティック", "Glow Sticks"), ("クリスタルの燭台", "Crystal Sconce")]),
    "ルリ砂漠": ("Glass Desert", [("ガラスの彫刻 炎", "Glass sculpture, flame (translated)"), ("ガラスの彫刻 稲妻", "Glass sculpture, lightning (translated)"), ("ガラスの彫刻 タワー", "Towering Glass Sculpture"), ("ヤシの木", "Palm Tree"), ("ヤシの若木", "Palm Sprout"), ("コイル草", "Coil Grass"), ("砂漠の遺跡の柱", "Ruined Desert Column"), ("砂漠の遺跡のブロック", "Ruined Desert Blocks")]),
    "ワイルド諸島": ("The Wilds", [("洞窟の岩", "Cave Rocks"), ("光る岩", "Glow Rocks"), ("切り出した岩", "Carved Rocks"), ("桃雲樹", "Peach Cloud Tree"), ("サンゴの柱 ワイルド諸島", "Wild Coral Columns"), ("草むら ワイルド諸島", "Wild Grass Patch"), ("草むら コットンフラワー", "Cotton Flower Patch")]),
    "ツルット谷": ("Nimble Valley", [("草むら ツルット谷", "Nimble Grass Patch"), ("ツルット谷の針葉樹", "Nimble Needle Tree"), ("マグネティコアのサンプル S", "Small Magneticore Array"), ("マグネティコアのサンプル L 縦長", "Tall Magneticore Array"), ("マグネティコアのサンプル L どっしり", "Sturdy Magneticore Array"), ("マグネティコアのサンプル L バランス", "Ornate Magneticore Array")]),
    "スライミュレーション": ("Slimeulation", [("バッテリータワー", "Battery Tower"), ("デジパネル", "Digi Panel"), ("デジツリー S", "Digi Tree"), ("デジツリー S#2", "Digi Shrub"), ("フィールドキット", "Field Kit"), ("補給品", "Supply Drop")]),
}
ndec = 0
for jp, (zone, items) in DEC.items():
    for sub, en in items:
        k = (jp, sub)
        w("| %s | %s | %s |" % (zone, en, R(k)))
        ndec += 1
        v = plan.get(k)
        if v is not None and v != "ポッド":
            print("NOT A POD PLAN", en, v)
w("\nThe match of a few Japanese decoration names to the English ones in TheGamer's pod list is by meaning (guess).")
used = 12 + 18 + 24 + 18 + 11 + ndec
print("rows listed", used, "decor", ndec, "recipes parsed", len(rec), "plans", len(plan))
open(base + "_work/tmp/sec7.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
