"use strict";
const assert=require("node:assert/strict");
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const mod=(a,b)=>((a%b)+b)%b;
const inv=(a,b)=>{for(let j=0;j<b;j++)if(mod(a*j,b)===1)return j;throw Error("nonunit");};
let sat=0,aps=0,corners=0;
const P=7*11,R=13*17,m=P*R;
for(const w of [4,5,6,8,9])for(const wp of [5,6,8,9,10])if(w!==wp)
for(let q=1;q<15;q++)if(gcd(q,m)===1)
for(let v=-4;v<=4;v++)if(v)for(let vp=-4;vp<=4;vp++)if(vp&&(17*v+13*vp)%q===0){
 const z=(17*v+13*vp)/q; if(!z)continue;
 const C=23, l=mod(C*inv(m,w),w),lp=mod(C*inv(m,wp),wp);
 for(let f=-4;f<=4;f++){
  const D=q*f*w*wp +m*(l*wp-lp*w);
  const lhs=z*P*(l/w-lp/wp);
  const rhs=z*D/(R*w*wp)- v*mod(f,13)/13-vp*mod(f,17)/17;
  assert(Math.abs(lhs-rhs-Math.round(lhs-rhs))<1e-9);sat++;
  for(const p of [13,17]){
   const d=gcd(w,wp),step=w*wp/d;
   const a=mod(D*inv(q*w*wp,p),p),b=mod((D+step)*inv(q*w*wp,p),p);
   assert.equal(mod(b-a,p),inv(q*d,p));aps++;
  }
 }
}
let smooth=-Infinity,err=-Infinity,rare=Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 smooth=Math.max(smooth,3*106500-2*z-3*s+2*q);
 err=Math.max(err,2*q-2*z-2.5*s+106500);
 rare=Math.min(rare,2000000-3*z-4*s-2750+2*43700);corners++;
}
assert.equal(smooth,-35070);
assert.equal(rare,13760);
assert(err<=-98125);
console.log({sat,aps,corners,smoothHalfMicro:smooth,rareHalfMicro:rare,errHalfMicro:err});
