"use strict";
const assert=require("node:assert/strict");
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const mod=(a,b)=>((a%b)+b)%b;
const inv=(a,q)=>{for(let j=0;j<q;j++)if(mod(a*j,q)===1)return j;throw Error("nonunit");};
let crt=0,cosets=0,corners=0,zero=0;
for(const p of [11,13,17,19])for(const r of [23,29,31])for(let q=2;q<28;q++)if(gcd(q,p*r)===1){
 const counts=Array(q).fill(0);
 for(let v=0;v<q;v++)for(let t=0;t<q;t++)counts[mod(r*v+p*t,q)]++;
 assert(counts.every(k=>k===q));cosets+=q;
 for(let j=-3*p;j<=3*p;j++)if(j){
  const cen=(x,m)=>mod(x+Math.floor(m/2),m)-Math.floor(m/2);
  const v=cen(q*j*inv(r,p),p),v1=cen(q*j*inv(p,r),r);
  const N=q*j-r*v-p*v1;
  assert.equal(mod(N,p*r),0);assert.equal(mod(r*v+p*v1+N,q),0);
  if(v===0||v1===0)zero++;
  crt++;
 }
}
let a=-Infinity,b=-Infinity,c=-Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 a=Math.max(a,-4*z-3*s+4*q-213000);
 b=Math.max(b,z+3*s+3*q-3000000);
 c=Math.max(c,6*s+4*q-4000000-213000);
 corners++;
}
assert.equal(a,-22470);assert.equal(b,-121895);assert.equal(c,-161890);
console.log({crt,cosets,zero,corners,distinctQuarterMicro:a,sameHalfMicro:b,sameSecondQuarterMicro:c});
