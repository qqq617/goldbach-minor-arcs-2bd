"use strict";
const as=(v,m)=>{if(!v)throw Error(m)},m=(a,q)=>(a%q+q)%q;
function g(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function iv(a,q){q=Math.abs(q);if(q===1)return 0;for(let t=1;t<q;t++)if(m(a*t,q)===1)return t;throw Error("inverse");}
const e=(a,q)=>{const t=2*Math.PI*m(a,q)/q;return [Math.cos(t),Math.sin(t)];};
const near=(x,y,s)=>as(Math.abs(x-y)<1e-8*Math.max(1,Math.abs(x),Math.abs(y)),s);
function rad(n){let r=1;for(let p=2;p*p<=n;p++)if(n%p===0){r*=p;while(n%p===0)n/=p;}return r*n;}
let signed=0,shared=0,gmore=0,zz=0,special=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[5,7,11,3],[7,3,5,11]])for(const A of [26,52,169])for(const eps of [1,-1])for(const k of [-2,1,2]){
 const Q=r*p,T=t1*t2,N=Q*T,per=N*rad(A),W=101,VD=79;
 if(g(A*k,N)>1)continue;
 for(const D of [-51,-52,-39,-26,-13,-6,-4,-2,-1,1,2,4,6,13,26,39,52])for(const xi of [2,4,7,9,11,13,17,19,26,52,169]){
  const g0=g(D,xi);
  if(A%g0!==0)continue;
  const d=D/g0,x=xi/g0,nd=m((A/g0)*iv(x,d),Math.abs(d)),cd=(nd*x-A/g0)/d;
  as(Number.isInteger(cd),"integral base");
  const D1=D+eps*k*xi, jzero=cd%x===0 ? -cd/x : null;
  const list=Array.from({length:19},(_,i)=>i-9);
  if(jzero!==null)list.push(jzero,jzero+1,jzero-1);
  function P(a,b,v){
   if(g(a,b)>1)return [0,0];
   const a1=a+eps*k*b, z0=+(a%t2===0)-1/t2+ +(v%t2===0)/t2, z1=+(a1%t1===0)-1/t1+ +((v===D?D1:-D1)%t1===0)/t1;
   let q0=0,q1=0;
   for(let u=0;u<Q;u++)if(g(u,Q)===1 && (v*u+a)%p===0 && ((v===D?D1:-D1)*u+a1)%r===0){
    for(const h of [-2,-1,1,2])if(g(h,Q)===1){const [re,im]=e(-eps*h*u,Q);q0+=re/Q;q1+=im/Q;}
   }
   return [z0*z1*q0,z0*z1*q1];
  }
  for(const j of list){
   const n=nd+d*j,C=cd+x*j;
   as(n*xi-D*C===A,"exact determinant");
   const [q1,q2]=P(n,C,D),[s1,s2]=P(n+d*per,C+x*per,D);
   near(q1,s1,"full period real");near(q2,s2,"full period imag");
   const [z1,z2]=P(-n,-C,-D);
   near(q1,z1,"reflected original real");near(q2,z2,"reflected original imag");
   if(C===0){zz++;if(Math.abs(xi)!==A)as(q1===0&&q2===0,"physical zero coefficient itself vanishes");else special++;continue;}
   const al=-W*n/(N*C),be=-VD*xi/(Q*C),a0=-W*D/(N*xi),lam=A*W/(T*VD*xi**2);
   near(al,a0+lam*be,"actual affine hats");
   near(1/be,-Q*(cd+x*j)/(VD*xi),"affine reciprocal real variable");
   const alr=-W*(-n)/(N*(-C)),ber=-VD*(-xi)/(Q*(-C));
   near(al,alr,"reflection same physical alpha on signed C");
   near(be,ber,"reflection same physical beta on signed C");
   signed++;if(g0>1)gmore++;if(g(C,N)>1)shared++;
  }
 }
}
function J(n,x){
 let t=1;for(let i=1;i<=n;i++)t*=x/(2*i);
 let z=t;for(let k=1;k<=60;k++){t*=-(x*x/4)/(k*(n+k));z+=t;if(Math.abs(t)<1e-17)break;}
 return z;
}
let graf=0;
for(const u of [0.13,0.55,1.9,3.2])for(const v of [0.23,0.85,2,3.2])for(const nu of [1,3,5,7]){
 let avg=0;
 for(let j=0;j<256;j++){
  const a=2*Math.PI*(j+.5)/256;
  avg+=J(0,Math.sqrt(Math.max(0,u*u+v*v-2*u*v*Math.cos(a))))*Math.cos(nu*a)/256;
 }
 near(avg,J(nu,u)*J(nu,v),"Graf coefficient constant/sign");graf++;
}
as(signed&&gmore&&shared&&zz&&special&&graf,"edge counts");
console.log(JSON.stringify({signed,gmore,shared,zz,special,graf}));