// prints the reviews of a saved Steam community page without the reader's name lines
const fs=require("fs");let t=fs.readFileSync(process.argv[2],"utf8");const max=+(process.argv[3]||900);
const parts=t.split(/\n(?=[\d,]+ (?:people|person) found this review helpful)/).slice(1);
parts.forEach((p,i)=>{const rec=/\nNot Recommended\n/.test(p)?"[-]":"[+]";const h=(p.match(/([\d.,]+) hrs on record/)||[])[1]||"?";const d=(p.match(/Posted: ([^\n]+)/)||[])[1]||"";
let b=p.replace(/^[\s\S]*?Posted: [^\n]+\n/,"").replace(/^(Early Access Review|Product received for free|Product refunded)\s*/,"");
b=b.split("\n").filter(x=>x.trim()).join(" ").replace(/\s+/g," ");
const cut=b.replace(/\s\S.{0,40}\s+([\d,]+ products in account)?\s*\d*\s*$/,"");
console.log("#"+(i+1)+rec+" "+h+"h "+d+": "+cut.slice(0,max));});
