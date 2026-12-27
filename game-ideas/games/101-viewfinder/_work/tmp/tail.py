import json,sys
R=[json.loads(l) for l in open('reviews/raw.jsonl')]
if __name__=='__main__':
    print(R[0].keys(), len(R))
    x=[(len(r['text']),r['n']) for r in R if 'text' in r]
    x.sort(reverse=True); print(len([1 for a,b in x if a>1500]),sum(a for a,b in x if a>1500)); print(x[:100])
