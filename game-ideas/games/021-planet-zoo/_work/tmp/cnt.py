import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
R=[json.loads(l) for l in open("reviews/raw.jsonl",encoding="utf-8")]
pats={"steam deck":"steam ?deck|legion go|rog ally|handheld","laptop/touchpad":"laptop|touchpad|trackpad|ноутбук|笔记本","controller":"controller|gamepad|手柄|contrôleur|manette|mando\\b|controle\\b","small text":"(small|tiny|microscopic|little|bigger|larger|scal\\w*) (text|font|letter|print|ui|writing)|(text|font|ui) (is |was |are |too |so |very )*(small|tiny|scal|size)|字(体)?(太)?小|schrift","color blind":"colou?r.?blind|farbenblind|色盲","camera":"camera|kamera|câmera|cámara|caméra|камер|视角|镜头|カメラ|카메라","grid":"\\bgrid|raster|网格|格子|сетк|grille|grelha|grade\\b","steam deck neg":"steam ?deck","alt tab":"alt ?[+-]? ?tab","undo":"\\bundo\\b|撤销","youtube":"youtube|you tube|b站|bilibili|视频教程|tutorial(s|e)? (on|auf|en|no) ","scroll wheel":"scroll|middle mouse|mouse ?wheel|滚轮|中键","keybind":"key ?bind|hotkey|shortcut|快捷键|remap|rebind","pause":"\\bpaus","multi monitor/ultrawide":"ultra ?wide|21:9|32:9"}
for k,p in pats.items():
    c=re.compile(p,re.I)
    print(k,"| pos",sum(1 for r in R if r["kind"]=="positive" and c.search(r["text"] or "")),"| neg",sum(1 for r in R if r["kind"]=="negative" and c.search(r["text"] or "")))
