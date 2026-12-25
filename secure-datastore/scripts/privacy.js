const {randomBytes,createCipheriv,createDecipheriv}=require('node:crypto');
function encrypt(text,key){const iv=randomBytes(12),c=createCipheriv('aes-256-gcm',key,iv);return Buffer.concat([iv,c.update(text,'utf8'),c.final(),c.getAuthTag()]);}
function decrypt(blob,key){const d=createDecipheriv('aes-256-gcm',key,blob.subarray(0,12));d.setAuthTag(blob.subarray(-16));return Buffer.concat([d.update(blob.subarray(12,-16)),d.final()]).toString('utf8');}
class Vault { constructor(){this.keys=new Map();} seal(id,text){if(this.keys.has(id))throw Error('Duplicate id');const key=randomBytes(32);this.keys.set(id,key);return encrypt(text,key);} open(id,blob){const k=this.keys.get(id);if(!k)throw Error('Key unavailable');return decrypt(blob,k);} revoke(id){const k=this.keys.get(id);if(k)k.fill(0);this.keys.delete(id);} }
async function ipfs(command,params={},body){const url=new URL('http://127.0.0.1:5001/api/v0/'+command);for(const [k,v] of Object.entries(params))url.searchParams.set(k,v);const r=await fetch(url,{method:'POST',body,signal:AbortSignal.timeout(15000)});if(!r.ok)throw Error(`IPFS ${command}: ${r.status} ${await r.text()}`);return r;}
async function add(blob){const f=new FormData();f.append('file',new Blob([blob]),'record.bin');return (await (await ipfs('add',{'cid-version':'1',pin:'true'},f)).json()).Hash;}
async function cat(cid){return Buffer.from(await (await ipfs('cat',{arg:cid})).arrayBuffer());}
module.exports={encrypt,decrypt,Vault,add,cat,ipfs};
