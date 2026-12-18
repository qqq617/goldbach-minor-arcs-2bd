"use strict";
const assert=require("node:assert/strict");
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const mod=(a,b)=>((a%b)+b)%b;
const inv=(a,m)=>{for(let b=0;b<m;b++)if(mod(a*b,m)===mod(1,m))return b;throw Error("not a unit");};
let lift=0, fibers=0;
for(let w=2;w<=22;w++)for(let q=1;q<=24;q++)for(let theta0=1;theta0<w;theta0++)if(gcd(theta0,w)===1) {
 const c=q*w;
 const Blist=[-2*q,-q,-q+1,0,1,q-1,q,2*q,2*q+1];
 for(const B of Blist)for(const m of [31,37,41,43].filter(m=>gcd(m,c)===1)){
  const mi=inv(m,c);
  let re=0,im=0;
  for(let t=0;t<q;t++){
   let th=theta0+t*w, delta=gcd(th,q), x=th/delta, c1=c/delta;
   assert.equal(gcd(delta,w),1); assert.equal(gcd(x,c1),1);
   assert.equal(mod(th*B*mi,c),delta*mod(x*B*inv(m,c1),c1));
   const arg=2*Math.PI*mod(th*B*mi,c)/c;
   re+=Math.cos(arg);im+=Math.sin(arg);fibers++;
  }
  let z=B%q===0?2*Math.PI*mod(theta0*(B/q)*inv(m,w),w)/w:0;
  const indicator=B%q===0?1:0;
  assert(Math.abs(re/q-indicator*Math.cos(z))<1e-10);
  assert(Math.abs(im/q-indicator*Math.sin(z))<1e-10);
  lift++;
 }
}
let worst=-Infinity, n=0;
for (let z of [289950,290050])for(let s of [299890,300185])for(let q of [562400,562500]){
 const h=z+s+q-1000000;
 assert.equal(s+h-2*z,2*s+q-z-1000000);
 worst=Math.max(worst, s+h-2*z);
 n++;
}
assert.equal(worst,-127080);
assert.equal(worst+121500,-5580);assert.equal(worst+121500+5400,-180);
console.log({lift,fibers,corners:n,worst,dyadSecond:worst+121500,afterUnweightedB:worst+121500+5400});
