"use strict";
const assert=require("node:assert/strict");
const mod=(a,b)=>((a%b)+b)%b;
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const inv=(a,p)=>{for(let j=0;j<p;j++)if(mod(a*j,p)===1)return j;throw Error("nonunit");};
let local=0, crt=0, corners=0;
for(const p of [31,37,41,43,47])for(let K=2;K<=5;K++){
 const d=Array.from({length:p},(_,i)=>{const v=Math.min(i,p-i);return v>0&&v<=K?1-v/(K+1):0;});
 const mu=d.reduce((a,b)=>a+b,0)/(p-1),D=d.map((x,i)=>x-(i?mu:0));
 for(let j=0;j<p;j++)if(Math.min(j,p-j)>2*K){
  let norm=0,tv=0,peak=0;
  const f=D.map((x,i)=>x*D[mod(i+j,p)]);
  for(let i=0;i<p;i++){const z=mod(i+j,p);assert.equal(d[i]*d[z],0);norm+=Math.abs(f[i]);tv+=Math.abs(f[i]-f[mod(i-1,p)]);peak=Math.max(peak,Math.abs(f[i]));local++;}
  assert(peak<=5*K/p);assert(norm<=20*K*K/p);assert(tv<=20*K/p);
 }
}
for(const P of [143,187])for(const R of [391,437])if(gcd(P,R)===1)
for(const p of [17,19,23])if(R%p===0)for(let q=1;q<21;q++)if(gcd(q,P*R)===1)
for(let h=-9;h<=9;h++)for(let j=-9;j<=9;j++){
 const r=R/p,m=P*R;
 assert.equal(mod(q*(h+P*j)*inv(m/p,p)-q*h*inv(m/p,p),p),mod(q*j*inv(r,p),p));crt++;
}
let a=-Infinity,b=-Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 a=Math.max(a,q-z-s);b=Math.max(b,z+3*s+3*q-3000000);corners++;
}
assert.equal(a,-27340);assert.equal(b,-121895);
console.log({local,crt,corners,distinct:w(a),sameHalfMicro:b});
function w(x){return x;}
