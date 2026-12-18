"use strict";
const assert=require("node:assert/strict");
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const mod=(a,b)=>((a%b)+b)%b;
const inv=(a,m)=>{let r=m,s=mod(a,m),u=0,v=1;while(s){const k=Math.floor(r/s);[r,s]=[s,r-k*s];[u,v]=[v,u-k*v];}assert.equal(r,1);return mod(u,m);};
const omega=(t)=>Math.max(0,1-Math.abs(t)); // exact linear example of the partition; smooth construction in text.
let reps=0,lifts=0,transport=0,corners=0;
for(let R=1;R<=28;R++)for(let t=-41;t<=41;t++){
 let z=0;for(let j=-2*R-10;j<=2*R+10;j++)z+=omega((t/17+j)/R);
 assert(Math.abs(z-R)<1e-10);reps++;
}
for(let w=2;w<=21;w++)for(let q=1;q<=24;q++)for(let x=1;x<q*w;x++)if(gcd(x,w)===1){
 const d=gcd(x,q),qp=q/d,y=x/d;
 assert.equal(gcd(y,qp*w),1);assert.equal(gcd(d,w),1);lifts++;
 for(const p of [29,31,37])if(q*w%p){
  assert.equal(mod(x*inv(q*w,p),p),mod(y*inv(qp*w,p),p));
  assert.equal(x*qp*w,y*q*w);transport++;
 }
}
let worst=-Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){worst=Math.max(worst,2*q+3*s-z-2000000);corners++;}
assert.equal(worst,-264395);
console.log({reps,lifts,transport,corners,worstQuarterMicro:worst});
