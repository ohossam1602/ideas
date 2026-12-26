exec(open('tmp/chk.py',encoding='utf-8').read())
rx=r"crash|stutter|freez|\bfps\b|\blag|performance|optimi|black screen|unplayable|overheat|вылет|лага|фриз|тормоз|оптимиз|崩溃|闪退|卡顿|优化|掉帧|帧数|卡死|落ち|カクつ|重い|クラッシュ|최적화|튕|렉|kasıyor|donma|kasma|çök|optimiz|lagg|ruckel|absturz|stürzt|abstürz|plante|saccade|ralent|congel|trava|travando|fecha sozinho|se cierra|se traba|tirones|crashe"
p=re.compile(rx,re.I)
pool=[r for r in R if r['kind']=='negative' and 362<=int(r['n'][1:])<=539]
hits=[r for r in pool if p.search(r['text'])]
print(len(hits),'of',len(pool))
