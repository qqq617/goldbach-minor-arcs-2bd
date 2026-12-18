'use strict';
const assert=require('node:assert/strict');
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
const mod=(a,b)=>((a%b)+b)%b;
const root=(n,q)=>[Math.cos(2*Math.PI*mod(n,q)/q),Math.sin(2*Math.PI*mod(n,q)/q)];
let charts=0,rows=0,duplicate=0;
for(const r of [3,5,7])for(const p of [5,7,11])if(r!==p){
 const Q=r*p,T=13*17;
 for(const eps of [-1,1])for(const b of [1,2,13])for(const beta of [1,2,4]){
  if(gcd(b*beta,Q)!==1)continue;
  const H=Math.min(r,p);
  const hs=Array.from({length:2*(H-1)},(_,i)=>i<H-1?i-(H-1):i-(H-2));
  const w=h=>mod(3*h+1,9)-4;
  const ht=hs.reduce((x,h)=>x+w(h),0);
  const pr=Array.from({length:p},(_,i)=>hs.filter(h=>mod(eps*T*h,p)===i).reduce((x,h)=>x+w(h),0));
  const pp=Array.from({length:r},(_,i)=>hs.filter(h=>mod(eps*T*h,r)===i).reduce((x,h)=>x+w(h),0));
  const mz=Array.from({length:Q},(_,i)=>i).filter(i=>gcd(i,Q)>1);
  let bySum=0,cycle=0;
  for(let u=-Q;u<=2*Q;u++){
   const D=u*b*beta,x0=p*pr[mod(D,p)]+r*pp[mod(D,r)]-ht;
   let re=0,im=0;
   for(const z of mz) for(const h of hs){const [x,y]=root(z*(D-eps*T*h),Q);re+=w(h)*x;im+=w(h)*y;}
   assert(Math.abs(re-x0)<1e-8&&Math.abs(im)<1e-8);rows++;
   if(u>=0&&u<p)cycle+=pr[mod(D,p)]**2;
   if(u>=0&&u<Q)bySum+=x0*x0;
   if(hs.filter(h=>mod(eps*T*h,p)===mod(D,p)).length>1)duplicate++;
  }
  assert.equal(cycle,pr.reduce((x,y)=>x+y*y,0));assert(bySum>=0);charts++;
 }
}
// U = 4,000,000. All corners rigid.
let lo=-Infinity,hi=-Infinity,x0=-Infinity;
for(const S of [590580,590620])for(const G of [108800,113000])for(const B of [0,296000]){
 lo=Math.max(lo,3*S-2000000+218750+8800+40000-G-B);
 hi=Math.max(hi,3*S-2000000+218750+8200+900-B);
 x0=Math.max(x0,2*B+G-3*S+2000000);
 assert(2*S+40000>=1221160);
}
assert.equal(lo,-69390);assert.equal(hi,-290);assert.equal(x0,933260);
console.log({charts,rows,duplicate,lo,hi,exceptionalHinge:x0});
