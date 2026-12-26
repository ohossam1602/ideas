import re,sys
sys.stdout.reconfigure(encoding='utf-8')
wiki={}
for l in open('_work/aw-34-foods.txt',encoding='utf-8'):
    c=[x.strip() for x in l.strip().strip('|').split('|')]
    if len(c)>=6 and re.search(r'\d',c[2] or ''):
        price,g=c[1],c[2]; sec=re.sub(r'[^\d]','',c[4].split('(')[0]); side='side' if '片面' in c[4] else ''
        cut=re.search(r'(\d+)片',c[5]); wiki[c[0]]=(price,g,sec,side,cut.group(1) if cut else ('too big' if '×(' in c[5] else ('no' if c[5].startswith('×') else c[5])))
mp={'T-bone steak':'Tボーンステーキ','Steak':'ステーキ','Beef chuck':'牛肩ロース','Burger patty':'バーガー肉','Duck breast':'鴨胸肉','Chicken breast':'鶏の胸肉','Chicken leg':'鶏もも肉','Pork chop (P)':'ポークチョップ','Pork tenderloin (P)':'ポークテンダーロイン','Pork shoulder (P)':'豚肩肉','Sausage':'ソーセージ','Trout':'マス','Cod':'タラ','Salmon fillet':'サーモンフィレ','Tuna':'マグロ','Shrimp':'エビ','Scallop':'ホタテ','Ham (P), box':'ハム','Pork ribs (P), box':'ポークリブ','Bacon (P)':'ベーコン','White sausage, box':'白ソーセージ','Potato':'ジャガイモ','Red potato':'レッドポテト','Onion':'玉ねぎ','Spring onion':'春タマネギ','Carrot':'人参','Tomato':'トマト','Beetroot':'ビーツ','Parsley root':'根パセリ','Parsnip':'パースニップ','Cucumber':'きゅうり','Courgette':'ズッキーニ','Aubergine':'ナス','Green / yellow pepper':'ピーマン','Red pepper':'赤ピーマン','Chilli pepper':'トウガラシ','Jalapeno':'ハラペーニョ','Brussels sprout':'芽キャベツ','Mushroom':'マッシュルーム','Garlic clove':'ニンニク','Ginger':'ショウガ丸ごと','Radish':'ラディッシュ','Pumpkin':'カボチャ','Corn on the cob':'軸つきトウモロコシ','Red cabbage':'紫キャベツ','Lemon':'レモン','Lime':'ライム','Orange':'オレンジ','Apple':'リンゴ','Banana, box':'バナナ','Pear, box':'梨','Strawberry':'イチゴ','Raspberry, box':'ラズベリー','Broccoli':'ブロッコリー','Asparagus':'アスパラガス','Egg':'卵','Mozzarella':'モッツァレラチーズ','Cheddar':'チェダーチーズ','Goat cheese':'ヤギチーズ','Halloumi, box':'ハルーミ','Gorgonzola, no recipe':'ゴルゴンゾーラチーズ','Parmesan, no recipe':'パルメザンチーズ','Mooncake, no recipe':'月餅','Bread':'パン','Burger bun, top':'バーガーバンズ(上)','Burger bun, bottom':'バーガーバンズ(下)','Fusilli, one portion':'フジッリ','Penne, one portion':'ペンネ','Potato dumpling':'じゃがいものダンプリング','Horseradish, no recipe':'ホースラディッシュ'}
print('wiki names:',len(wiki))
missing=[k for k,v in mp.items() if v not in wiki]
print('unmapped:',missing)
print('wiki keys not mapped:',[k for k in wiki if k not in mp.values()])
txt=open('02-content.md',encoding='utf-8').read().split('## 6. Foods')[1].split('**Fresh herbs')[0]
bad=0;n=0
for line in txt.split('\n'):
    c=[x.strip() for x in line.strip().strip('|').split('|')]
    if len(c)!=10 or c[0] in ('Food','---'): continue
    for i in (0,5):
        name=c[i]
        if not name: continue
        w=wiki.get(mp.get(name,'')); 
        if not w: continue
        n+=1
        price,g,sec,cut=c[i+1],c[i+2],c[i+3],c[i+4]
        side=''
        if sec.endswith(' side'): sec=sec[:-5]; side='side'
        exp=(w[0] if w[0] else '?',w[1],w[2] if w[2] else '?',w[3],w[4])
        if (price,g,sec,side,cut)!=exp: bad+=1; print('DIFF',name,'file',(price,g,sec,side,cut),'wiki',w)
print('checked',n,'bad',bad)
