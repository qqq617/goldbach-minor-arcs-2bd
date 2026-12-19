"use strict";
const mod=(x,p)=>(x%p+p)%p;
function close(x,y,t=2e-9){return Math.abs(x-y)<t;}
function C(p,l){return [Math.sqrt(p)*l/(p+1),l*l/(p+1)-1/p];}
function RS(p,l){return (1+1/p)/((1-1/p)*((1+1/p)**2-l*l/p));}
const cabs=v=>Math.hypot(v[0],v[1]);
function exp(x){return [Math.cos(2*Math.PI*x),Math.sin(2*Math.PI*x)]}
function mul(a,b){return [a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]]}
function scl(a,v){return [v*a[0],v*a[1]]}
function eq(a,b){return cabs([a[0]-b[0],a[1]-b[1]])<1e-8}
let sph=0,st=0,ps=0,unit=0,divisor=0;
for(const p of [3,5,7,11,37,101]){
 for(const l of [0,.2,-.7,1.15,-1.8,2.0]){
  const [a,b]=C(p,l),det=1-2*a*a+2*a*a*b-b*b,inv=(a*a-b)/det;
  const r=RS(p,l);
  if(!close(inv,r/p))throw Error("spherical endpoint");
  for(const u0 of [.1,.3,1.78,3.33]){
   const u=exp(u0),uu=mul(u,u);
   if(!eq(scl(uu,inv/r),scl(uu,1/p)))throw Error("spherical phase");
   sph++;
  }
 }
 for(const delta of [-1,1])for(const u0 of [.27,1.1,2.67,4.9]){
   const u=exp(u0),uu=mul(u,u),l=scl(u,delta/Math.sqrt(p)),R=1/(1-1/p**2);
   const a=scl(l,1/Math.sqrt(p)),off=scl(a,-1/(1-cabs(a)**2));
   const ef=scl(u,-delta);
   if(!eq(scl(mul(off,ef),1/R),scl(uu,1/p)))throw Error("Steinberg degree one lower");
   st++;
   for(const mu0 of [-.2,0,.87,1.49]) {
    const mu=exp(mu0),muInv=exp(-mu0),la=mul(u,muInv);
    const b=scl(la,1/Math.sqrt(p)),off2=scl(b,-1/(1-cabs(b)**2));
    // Actual single relative epsilon tau(eta²)/sqrt p (unit times finite phase).
    const root=exp(2.73),ef2=mul(mul(u,mu),root),Rf=1/(1-1/p);
    if(!eq(scl(mul(off2,ef2),1/Rf),scl(mul(uu,root),-1/Math.sqrt(p))))throw Error("principal degree-one lower");
    ps++;
   }
 }
 const stpool=(p-2)/(p-1)/(1-1/p**2), sphBound=RS(p,2)*(p-2)/((p-1)*(p+1));
 if(Math.abs(stpool-1)>2/p||sphBound>10/p)throw Error("retwist population weights");
 unit++;
}
// Old density local volume ratios, including differences from primitive 0↔1↔2.
for(const p of [3,5,7,11,17])for(let a=0;a<=2;a++)for(let b=0;b<=2;b++){
 const v=[1,p+1,p*(p+1)];
 if(!close(v[b]/v[a]/(v[2]/v[a]),v[b]/v[2]))throw Error("volume cancellation");
 divisor++;
}
const scale=4000000;
const oneRaw=15320,theta=437500,loss=14800;
const scalarError=oneRaw+theta+loss-4*147645,
 oneLow=scalarError+2000,
 bothLow=oneRaw+theta+loss-8*147645+(4*147655+4*40000)/2+4000,
 restore=5*147655+3*40000-1000000+8550+14800;
if(scalarError!==-122960||oneLow!==-120960||bothLow!==-334230||restore!==-118375)throw Error("scale "+[scalarError,oneLow,bothLow,restore]);
const result={sph,st,ps,unit,divisor,scale,scalarError,oneLow,bothLow,restore};
if(typeof text==="function")text(result);else console.log(result);
