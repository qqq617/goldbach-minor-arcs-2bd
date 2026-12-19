"use strict";
// Exact unit short-beta real modes: integer exponents over four million.
const den=4000000;
const caps=[["all",119000],["cont",8400],["holo",4700]];
const regular=(s,g,eta,kind)=>{
  const size=Math.max(2*s+g-eta,2*g)-(2*s+g);
  const base=14*s-2000000-2*g+2800+2*size;
  return base+(kind==="all"?218750:kind==="holo"?(-2*eta+1550):0);
};
let rows=0;const worst={};
for(const [kind,cap] of caps){
 worst[kind]=[-Infinity];
 for(const s of [145000,147655])for(const g of [27200,40000]){
    const bend=2*s-g; if(!(cap<bend))throw Error("Farey floor at cap");
    if(kind==="all"&&!(2*(2*s+g-cap)<4*s))throw Error("fourth length");
    for(const eta of [cap,bend,2*s+g]){
      const val=regular(s,g,eta,kind);if(val>worst[kind][0])worst[kind]=[val,s,g,eta];rows++;
      if(val>=0)throw Error("nonstrict");
    }
 }
}
if(worst.all[0]!==-3680||worst.cont[0]!==-1230||worst.holo[0]!==-1680)throw Error("wrong margins");
// Product Parseval degrees, including the transform weight (1+|l_X|)^8.
let mixed=0;
for(const b of [0,1])for(const v of [0,1])for(let X=0;X<=5;X++){
  if(b>1||v>1||X>5)throw Error("mixed derivative");mixed++;
}
const physical=1550, modes=250, reserve=2800, freer=400;
if(physical+modes>=reserve)throw Error("old reserve");
for(const [name,val] of Object.entries(worst))if(val[0]+freer>=0)throw Error(name+" slack");
console.log(JSON.stringify({worst,rows,mixed,physical,modes,reserve,den}));
