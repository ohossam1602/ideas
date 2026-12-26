exec(open('kcode.py',encoding='utf-8').read().split("which=")[0])
T={'calm':r'癒|のんびり|まったり|ゆったり|ほのぼの|ほっこり|平和|ゆるい|ゆるーく|ゆっくり',
'look':r'(きれい|綺麗|キレイ|美し|かわい|可愛)',
'decor':r'島クリ|島作り|島づくり|模様替え|部屋作り|部屋づくり|家作り|レイアウト|コーデ|カスタマイズ|インテリア|マイデザ|自由度|自分の島',
'pandemic':r'コロナ|外出自粛|ステイホーム|自粛|おうち時間|引きこもり',
'family':r'子供|子ども|こども|娘|息子|家族|妻|嫁|(?<![大丈工凡])夫(?![々婦])|姉妹|親子|兄弟|孫',
'sound':r'(BGM|音楽|サウンド).{0,20}(良|よ|いい|最高|癒|好き|素晴|心地)|癒.{0,6}(BGM|音楽)'}
import collections
for key,pat in T.items():
    n=0; five=0; ids=[]
    for k,rid,v in items:
        if re.search(pat,re.sub(r'\s+',' ',v['text'])): ids.append(k)
    print(key,len(ids))
