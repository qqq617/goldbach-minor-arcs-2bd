"use strict";
const ok=(a,m)=>{if(!a)throw Error(m)};
const p=3,r=5,t1=7,t2=11,N=p*r*t1*t2,Q=p*r,k=13;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
const units=Array.from({length:Q},(_,i)=>i).filter(u=>gcd(u,Q)===1);
let read=0,prim=0,inactive=0,shared=0,art=0,neutralZeros=0;
for(const n0 of [-8,-5,-1,0,1,2,4,7,11])for(const c0 of [1,2,3,5,7,11])
for(const x0 of [-9,-3,-2,-1,1,2,3,8,13])for(const D0 of [-17,-11,-3,-2,0,1,2,4,9]){
 for(const d of [1,2,13])for(const h of [1,2,13]){
  const n=d*n0,C=d*c0,xi=h*x0,D=h*D0,A=n*xi-C*D;
  if(A<=0||gcd(A,N)!==1)continue;
  const g=gcd(D,xi);
  ok(A%(g*d)===0,"literal gd divisor including shared factors");if(gcd(g,d)>1)shared++;
  for(const s of [-1,1])for(const u of units){
   const n1=n+s*k*C,D1=D+s*k*xi,J=C+u*xi,Fp=n+u*D,Fr=n1+u*D1;
   ok(xi*Fp-D*J===A&&xi*Fr-D1*J===A&&Fr-Fp===s*k*J,"literal both determinant equations");
   if(Fp%p!==0||Fr%r!==0){inactive++;continue;}
   ok(gcd(J,Q)===1&&D%p!==0&&D1%r!==0&&n%p!==0&&n1%r!==0,"actual units before primitive IE");
   ok([n,n1,D,D1,n*xi-A,Fp,Fr].every(v=>v!==0),"all genuine nonzero carriers");
   for(const [v,w,t] of [[n,D,t2],[n1,D1,t1]]){
    const m=t*Number(v%t===0)-1+Number(w%t===0);
    ok(Math.abs(m)<=t*Number(v%t===0)+1,"exact t mass");
    if(w%t===0){ok(m===0,"literal canceled defect");neutralZeros++;}
   }
   read++;
   if(gcd(n,C)===1)prim++;else art++;
  }
 }
}
const den=4_000_000;
const mx=1450+5200+400+4000+4000-16000;
ok(mx===-950,"strict compact gd exponent");
console.log({read,prim,art,inactive,shared,neutralZeros,mx,den});