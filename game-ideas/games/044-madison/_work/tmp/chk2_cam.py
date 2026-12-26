import json,re
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
P=[r for r in R if r['n'].startswith('P')]
def c(rx): x=re.compile(rx,re.I); return sum(1 for r in P if x.search(r['text']))
print('camera/photo', c(r'camera|photo|polaroid|\bpics?\b|picture|камер|фото|相机|相機|照片|拍照|카메라|사진|kamera|cámara|câmera|\bfotos?\b|appareil'))
print('camera only', c(r'camera|polaroid|камер|相机|相機|카메라|kamera|cámara|câmera|appareil'))
print('price', c(r'price|cost|\$|usd|€|short|length|цена|коротк|价格|太短|가격|precio|corto|preço|curto|fiyat|kısa'))
