// Exact tight exponent checker, units 1/2,000,000.
const assert=(x,m)=>{if(!x)throw Error(m)};
let peak=-Infinity,corners=0;
for(const s of [147645,147655])for(const u of [-500,225])for(const w of [-250,250])
for(const z of [-250,250])for(const bB of [0,3500]){
 peak=Math.max(peak,6*s-1000000+u+w+z+2800-2*bB);corners++;
}
assert(peak===-110545,"strict exponent");
const res={corners,peak,denominator:2000000};
if(typeof text==="function")text(res);else console.log(JSON.stringify(res));
