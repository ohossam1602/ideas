import io,json,glob,re
ids=['1160920','671970']
for i in ids:
    f=glob.glob(f'pages/store-steampowered-com-api-appdetails-appids-{i}-*.txt')
    if not f: print(i,'no file'); continue
    s=io.open(f[0],encoding='utf-8').read()
    j=s[s.find('{'):]
    try: d=json.JSONDecoder().raw_decode(j)[0][i]['data']
    except Exception as e: print(i,'parse fail',e); print(s[:300]); continue
    cats=[c['description'] for c in d.get('categories',[])]
    print('##',i,d.get('name'),'|',d.get('release_date',{}).get('date'),'|',(d.get('price_overview') or {}).get('initial_formatted') or (d.get('price_overview') or {}).get('final_formatted'),'|',d.get('developers'),'|',[g['description'] for g in d.get('genres',[])])
    print('  multi:',[c for c in cats if 'layer' in c or 'Co-op' in c])
    print('  ',re.sub('<[^>]+>','',d.get('short_description',''))[:330])
