exec(open('kcode.py',encoding='utf-8').read().split("which=")[0])
T={'terra':r'島クリ(エイター)?.{0,40}(し?づら|にくい|作業|面倒|めんど|大変|難し|遅|解放|マイル)|地形.{0,30}(づら|にくい|面倒|大変|難し)','online':r'通信|オンライン|マルチ','controls':r'操作性(が|は)?(悪|最悪|いまいち|イマイチ|良くな|よくな)|操作が(し?づら|しにく|難し|悪)|視点|カメラ','more':r'あき(る|て|が|っ)|つまら|面白くな|卒業|やらなく|続かな|放置','grind':r'作業|単調|面倒|めんど','bored':r'飽き|やること(が|も)?(な|少)|やる事(が|も)?(な|少)|目的|目標|ゴール','ui':r'いちいち|UI|テンポ|1個ずつ|１個ずつ|一個ずつ|1個1個|一つ一つ|ひとつひとつ|不親切','time':r'翌日|リアルタイム|実時間|時間が現実|明日まで|待ち時間'}
for key in sys.argv[1].split(','):
    pat=T[key]; hits=[]
    for k,rid,v in items:
        t=re.sub(r'\s+',' ',v['text'])
        m=re.search(pat,t)
        if m: hits.append('K%d(%s*) %s'%(k,v['sc'].get('満足度'),t[max(0,m.start()-30):m.end()+22]))
    print('=== %s: %d'%(key,len(hits))); print('\n'.join(hits))
