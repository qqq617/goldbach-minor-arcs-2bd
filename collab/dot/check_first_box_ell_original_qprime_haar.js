"use strict";
const assert=require("node:assert/strict");
const mod=(a,q)=>((a%q)+q)%q;
const pc=(xs)=>xs.reduce((a,b)=>a*b,1);
let haar=0,split=0,corner=0;
for(const p of [5,7,11,13,17,19,23,29,31,37])for(let u=-p+1;u<p;u++)if(u!==0)
for(let t=0;t<p;t++){
 const c=Array(p).fill(0);for(let a=1;a<p;a++)c[mod(-u*t*a,p)]++;
 if(t===0){assert.equal(c[0],p-1);assert(c.slice(1).every(v=>v===0));}
 else {assert.equal(c[0],0);assert(c.slice(1).every(v=>v===1));}
 haar++;
}
for(let t=0;t<512;t++){
 const Z=[0,1,2,3].map(i=>(t*(i+1)+3*i)%11-5);
 const M=[0,1,2,3].map(i=>(t*(2*i+1)+i)%5-2);
 let rhs=0;
 for(let bits=1;bits<16;bits++){
  const s=[0,1,2,3].filter(i=>(bits>>i)&1).length;
  rhs+=((-1)**(s+1))*pc(Z.map((z,i)=>((bits>>i)&1)?M[i]:z));
 }
 assert.equal(rhs,pc(Z)-pc(Z.map((z,i)=>z-M[i])));split++;
}
let maxMean=-Infinity,maxFloor=-Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 maxMean=Math.max(maxMean,z+q-1000000);
 maxFloor=Math.max(maxFloor,2*(5400+5500)+2*s+q-z-1000000);corner++;
}
assert.equal(maxMean,-147450);assert.equal(maxFloor,-105280);
console.log({haar,split,corner,worstOneMean:maxMean/2,floor:maxFloor});
