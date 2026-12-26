import json,glob,os
D=r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\pages'
def load(k):
    p=glob.glob(os.path.join(D,'raw-githubusercontent-com-norviah-animal-crossing-master-json-data-'+k+'-*.txt'))[0]
    t=open(p,encoding='utf-8').read(); return json.loads(t[t.index('['):])
