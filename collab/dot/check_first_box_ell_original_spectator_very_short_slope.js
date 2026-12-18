"use strict";
const assert=require("node:assert/strict");
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const mod=(a,b)=>((a%b)+b)%b;
let ap=0,nonzero=0,corners=0;
for(const p of [31,37,41,43])for(let q=2;q<=27;q++)if(gcd(q,p)===1)
for(let v=-8;v<=8;v++)if(v)for(let t=-8;t<=8;t++)if(t){
 const d=gcd(q,Math.abs(v)),sol=[];
 for(let r=1;r<=3*q;r++)if((r*v+p*t)%q===0)sol.push(r);
 if(t%d!==0)assert.equal(sol.length,0);
 else{
  assert.equal(sol.length,3*d);assert(sol.every(r=>mod(r-sol[0],q/d)===0));ap++;
 }
}
for(const p of [11,17,23])for(const r of [29,31])for(let q=2;q<29;q++)if(gcd(q,p*r)===1)
 for(let v=1;v<q;v++){assert(mod(p*v,q)!==0);assert(mod(r*v,q)!==0);nonzero++;}
let d=-Infinity,e=-Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 d=Math.max(d,2*q-2*z-2*s+43700);e=Math.max(e,2*s+2*q-2000000+43700);corners++;
}
assert.equal(d,-10980);assert.equal(e,-230930);
console.log({ap,nonzero,corners,distinctHalfMicro:d,sameHalfMicro:e});
