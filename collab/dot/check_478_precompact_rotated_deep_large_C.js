// The exact exponents are recorded in units 1 / 1,600,000,000.
const assert=(x,m)=>{if(!x)throw Error(m)};
const d=1600000000;
function E0({s,g,u,w,z,b}) {
 // arguments units 1/10^6
 return 800*(7*s-g+u+w+z)-800000000-1600*b+1280000;
}
let peak=-Infinity, corners=0;
for(const s of [147645,147655])for(const g of [27200,40000])
for(const u of [-500,225])for(const w of [-250,250])for(const z of [-250,250])
for(const b of [0,3500]){
 peak=Math.max(peak,E0({s,g,u,w,z,b}));corners++;
}
assert(peak===6968000,"baseline .004355");
const theta=175000000;
const cmin=196800000; // .123
const radiusMin=147645+27200-25-500-25-250-250;
assert(radiusMin===173795,"tight weighted-radius minimum");
const wmin=277920000; // .1737
const b1=peak+theta-cmin+175*Math.max(0,2*cmin-wmin)/1600;
const bb=peak-118116000+theta-cmin+175*(2*cmin)/1600;
assert(b1===-2179500,"b=1 deep corner");
assert(bb===-89898000,"b>1 deep corner");
const res={corners,peak,b1,bb,denominator:d};
if(typeof text==="function")text(res);else console.log(JSON.stringify(res));
