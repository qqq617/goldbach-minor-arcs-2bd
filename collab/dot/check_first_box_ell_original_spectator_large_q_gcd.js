"use strict";
const assert=require("node:assert/strict");
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const mod=(a,m)=>((a%m)+m)%m;
let both=0,one=0,gates=0;
for(let a=1;a<=34;a++)for(const p of [31,37,41,43])for(const r of [47,53,59].filter(r=>gcd(a,p*r)===1)){
 const P=p*r;
 for(let u=-8;u<=8;u++)if(u)for(let v=-8;v<=8;v++)if(v){
  const s=mod(u*r+v*p,P),k=(s-u*r-v*p)/P;
  for(let theta=0;theta<a;theta++)if(mod(s-theta*P,a)===0){
   const d=gcd(a,((theta-k)*p-u));
   assert.equal(mod(((theta-k)*p-u)*r-v*p,a),0);
   assert.equal(mod(v,d),0);assert(Math.abs(v)>=d);both++;
  }
 }
 for(let s=0;s<P;s++)for(let u=-2;u<=2;u++)if(u&&mod(s-u*r,p)===0){
  for(let theta=0;theta<a;theta++)if(mod(s-theta*P,a)===0){
   assert.equal(gcd(p,a),1);one++;
  }
 }
}
for(const P of [13,17])for(const R of [35,55])for(const T of [77,91])if(R!==T&&gcd(P,R*T)===1)
for(let s=1;s<P;s++)for(let q=1;q<19;q++)for(let q1=1;q1<19;q1++)if(gcd(q,P*R)===1&&gcd(q1,P*T)===1)
for(let t=1;t<16;t++)for(let t1=1;t1<16;t1++)if(gcd(t,R)===1&&gcd(t1,T)===1&&(R*s+P*t)%q===0&&(T*s+P*t1)%q1===0){
 const a=gcd(q,q1),D=t*T-t1*R;assert(D!==0);assert.equal(mod(D,a),0);gates++;
}
let worst=-Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500])
 worst=Math.max(worst,z+5*s+4*q-4000000-51900);
assert.equal(worst,-10925);
console.log({both,one,gates,worstHalfMicro:worst});
