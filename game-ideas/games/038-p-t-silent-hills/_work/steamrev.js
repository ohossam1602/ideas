// prints Steam reviews from a saved appreviews page: only those that match a pattern, or all, shortened, without names
const fs=require("fs");
let t=fs.readFileSync(process.argv[2],"utf8"); t=t.slice(t.indexOf("{"));
let j; try{ j=JSON.parse(t);}catch(e){console.log("not json",e.message);process.exit()}
const re=process.argv[3]?new RegExp(process.argv[3],"i"):null; const max=+(process.argv[4]||500);
const r=j.reviews||[]; console.log("reviews in file:",r.length,"cursor:",j.cursor,JSON.stringify(j.query_summary||{}));
r.forEach((x,i)=>{ if(re&&!re.test(x.review)) return; let s=x.review.replace(/\s+/g," "); if(re){const k=s.search(re); s=(k>max/2?"..."+s.slice(k-max/2,k+max/2):s.slice(0,max));} else s=s.slice(0,max);
 console.log("#"+(i+1)+(x.voted_up?" [+] ":" [-] ")+Math.round((x.author.playtime_at_review||x.author.playtime_forever)/60)+"h "+s);});
