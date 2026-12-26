exec(open('tmp/chk.py',encoding='utf-8').read())
import statistics
h=sorted(r['hours_then'] for r in R if r['kind']=='negative')
print(len(h), h[548], h[549], statistics.median(h), sum(1 for x in h if x<2), sum(1 for x in h if x>26.6), sum(1 for x in h if x>26.5))
