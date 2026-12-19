"use strict";
const assert=(x,s)=>{if(!x)throw Error(s||"assert");};
const rel=(x,y)=>Math.abs(x-y)<1e-10*(1+Math.abs(x)+Math.abs(y));
let primeRatios=0,centers=0,angular=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[5,7,11,13],[7,11,13,17],[11,13,17,19]]){
 const Q=r*p,T=t1*t2,R=r*t1,Pp=p*t2,N=Q*T;
 for(const k of [-25,-9,-2,2,9,25])for(const f of [1,Math.abs(k)])for(const j of [1,4,19,67]){
   const c=Pp*j,k0=k/f;
   for(const Aval of [2,11,31]){
     for(const B of [7,23])for(const V of [29,71]){
       const J=Math.sqrt(Aval*B*V)/(Pp*Math.sqrt(R));
       const X=J/j;
       assert(rel(Aval*B/(Pp*J),N*J/V));centers++;
       for(const a of [-8,-1,2,9])for(const b of [-7,-3,1,11]){
         const l1=B*a/(k0*c),l2=V*b/(r*c);
         const Y=t1*b,Z=f*a;
         assert(rel(l1*l2/(X*X),Z*Y/(k*Aval)));
         primeRatios++;
       }
     }
   }
 }
}
for(const X of [16,125,3375,1000000])for(const tau of [0.5,0.8,1.2,2])for(const sign of [-1,1]){
 const d=X**(2/3);
 for(const e1 of [-d,-0.17*d,0,0.63*d,d])for(const e2 of [-d,0,d]){
   const a=sign*X+e1,b=sign*X+e2, l1=a*tau,l2=b/tau;
   assert(rel((a+b)**2-(a-b)**2,4*l1*l2));
   assert(Math.abs(l1*l2-X*X)<=3*X**(5/3)+1e-7);
   if(X>1)assert(Math.sign(l1)===sign&&Math.sign(l2)===sign);
   angular++;
 }
}
const den=4000000, physical=1450, largeY=750, aliases=800;
const working=physical+largeY+aliases;
const cut=4000, thin=4000, cubic=8000, grad1=3800,grad2=6000;
assert(working===3000&&working-cut===-1000&&working-thin===-1000&&working-cubic===-5000);
assert(Math.min(grad1,grad2)===3800);
const minClass=145000-2275;
assert(minClass>140000);
console.log(JSON.stringify({primeRatios,centers,angular,den,physical,largeY,aliases,working,scalarMargin:working-cut,smallJMargin:working-thin,cubicMargin:working-cubic,gradientGain:Math.min(grad1,grad2),minClass},null,2));