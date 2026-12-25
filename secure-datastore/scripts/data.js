const fs=require('node:fs'), crypto=require('node:crypto');
const sizes=[1,31,32,33,64,128,256,512,640,1024,2000];
function payload(seed,size){let s=seed>>>0; return Array.from({length:size},()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return String.fromCharCode(65+s%26)}).join('');}
if(require.main===module){const rows=[11,22,33].flatMap(seed=>sizes.map(size=>({seed,size,payload:payload(seed,size)}))); fs.writeFileSync('data/synthetic.json',JSON.stringify(rows,null,2)+'\n'); const files=['data/synthetic.json','data/genome.csv'];fs.writeFileSync('data/manifest.json',JSON.stringify({source:'Synthetic ASCII; genome: paper section 5.1, CC BY 4.0',schema:{seed:'integer',size:'ASCII bytes',payload:'string'},files:files.map(path=>({path,sha256:crypto.createHash('sha256').update(fs.readFileSync(path)).digest('hex')}))},null,2)+'\n');}
module.exports={sizes,payload};
