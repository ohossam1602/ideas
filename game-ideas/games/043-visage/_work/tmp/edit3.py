import re
def s(f,a,b):
    t=open(f,encoding='utf-8').read(); assert t.count(a)==1,(f,t.count(a),a[:60]); open(f,'w',encoding='utf-8').write(t.replace(a,b))
s('12-sources.md','list in section 12 of the notes (round 3): price, money, sale, refund, worth, expensive and the like | see notes |',"price, money, sale, discount, expensive, worth, bucks, currency signs; 价格 打折 贵 值; цен-, скидк-, дорог-; Preis, teuer, Sale; 가격 할인; 値段 セール; fiyat, indirim; prix, promo, cher; precio, preço, oferta, caro. The 79 were counted in the last check, not in this round; its own list is not kept, this one reaches 78 of them (N793 names a price without such a word) | 255 |")
s('09-what-players-disliked.md','(counted like the others)','(79 counted by the same method in the last check)')
s('09-what-players-disliked.md','9 of the first 110 negative reviews, about 6 in each later hundred.','9 of the first 110 negative reviews, then between 1 and 10 in each hundred.')
t=open('_work/notes.md',encoding='utf-8').read(); i=t.index('- 09-9: 79'); 
t=t[:i]+t[i:].replace('- 09-9: 79','- 09-9 (counted in check 3, not by me): 79',1); open('_work/notes.md','w',encoding='utf-8').write(t)
