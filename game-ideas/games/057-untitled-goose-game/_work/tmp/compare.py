# counts how many of the read reviews name another game or film
import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding="utf-8",errors="replace")
G={"Hitman":r"hitman|хитман|杀手(?!锏)|agent ?47|에이전트 ?47|히트맨|ヒットマン",
"Metal Gear":r"metal gear|metal goose|solid snake|\bmgs\b|潜龙谍影|合金装备|메탈 ?기어|メタルギア|метал гир|metal geese",
"Neighbours from Hell":r"neighbou?rs? (back )?from hell|как достать соседа|整蛊邻居|整蠱鄰居|整人邻居|地狱邻居|惡鄰|恶邻|komşu|vecinos? (del|desde el) infierno|sąsiad|böse nachbarn|vizinho|이웃|surprise neighbor|поймать соседа|достать соседа",
"Goat Simulator":r"goat sim|模拟山羊|模擬山羊|симулятор козла|염소 시뮬|simulador de cabra|goat",
"Overcooked / Moving Out / It Takes Two":r"overcooked|moving out|it takes two|胡闹厨房|双人成行|分手厨房",
"Donut County":r"donut county","Katamari":r"katamari|塊魂|块魂","Octodad":r"octodad",
"Little Kitty / Stray":r"little kitty|\bstray\b","Thank Goodness You're Here":r"thank goodness",
"Squirrel with a Gun":r"squirrel with","Big Walk":r"big walk","Goosebumps/GTA":r"\bgta\b|grand theft",
"Assassin's Creed / Thief / Splinter Cell":r"assassin|splinter cell|\bthief\b|dishonored|刺客",
"Commandos / Desperados":r"commandos|desperados|盟军敢死队","Wallace & Gromit / Shaun / Mr Bean / Looney":r"wallace|gromit|shaun the sheep|mr\.? ?bean|憨豆|looney|tom and jerry|tom & jerry|猫和老鼠|том и джерри",
"Dark Souls":r"dark souls|黑魂|дарк соулс","A Short Hike":r"short hike","Portal":r"\bportal\b","Animal Crossing":r"animal crossing","Escape Room":r"escape room|密室","Dog/other animal sims":r"catlateral|cat simulator|dog simulator"}
rows=[]
for l in open(r"D:\Omar Games\games\057-untitled-goose-game\_work\reviews\raw.jsonl",encoding="utf-8",errors="replace"):
    try:r=json.loads(l)
    except ValueError:continue
    if r.get("n"): rows.append(r)
print(len(rows))
for k,rx in G.items():
    h=[r["n"] for r in rows if re.search(rx,r.get("text") or "",re.I)]
    n=[x for x in h if x[0]=="N"]; p=[x for x in h if x[0]=="P"]
    print(f"{k}: {len(h)} (neg {len(n)}, pos {len(p)})  {' '.join((n[:6]+p[:14]))}")
