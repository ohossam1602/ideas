import json,re,sys
r=json.load(open(r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\reviews\kakaku.json',encoding='utf-8'))
items=sorted(r.items(),key=lambda kv: kv[1]['date'],reverse=True)
items=[(k+1,rid,v) for k,(rid,v) in enumerate(items)]
T={
 'break':r'壊れ',
 'talk':r'会話|セリフ|台詞',
 'load':r'ロード(?!ゲーム)',
 'one':r'島.{0,14}(1つ|一つ|１つ|ひとつ|1個)|(1つ|一つ|１つ|ひとつ).{0,8}島|代表|セーブデータ|別の本体|アカウント',
 'events':r'イベント.{0,8}(少|な[いく]|減|物足)|(少な|物足).{0,10}イベント',
 'mini':r'ミニゲーム',
 'less':r'前作.{0,30}(劣|少|削|良|楽し|よかっ)|(とび森|とびだせ|おい森|過去作|3DS|DS版).{0,20}(方が|ほうが|より)|物足り|ボリューム.{0,6}(少|な)',
}
which=sys.argv[1].split(',')
for key in which:
    pat=T[key]
    hits=[]
    for k,rid,v in items:
        t=re.sub(r'\s+',' ',v['text'])
        ms=list(re.finditer(pat,t))
        if ms:
            m=ms[0]
            hits.append('K%d(%s*) %s'%(k,v['sc'].get('満足度'),t[max(0,m.start()-28):m.end()+28]))
    print('=== %s: %d'%(key,len(hits)))
    print('\n'.join(hits))
