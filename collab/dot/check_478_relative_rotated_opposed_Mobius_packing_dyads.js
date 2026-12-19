"use strict";
const as=(b,m)=>{if(!b)throw Error(m)};
const mod=(a,b)=>(a%b+b)%b;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,q){for(let j=1;j<q;j++)if(mod(a*j,q)===1)return j;throw Error("unit");}
function pfs(n){const r=[];for(let p=2;p*p<=n;p++)if(n%p===0){r.push(p);while(n%p===0)n/=p;}if(n>1)r.push(n);return r;}
function mu(n){let k=1;for(const p of pfs(n)){if(n%(p*p)===0)return 0;k=-k;}return k;}
const near=(a,b)=>as(Math.abs(a-b)<1e-9,"positive weight");
const ds=n=>{const out=[];for(let i=1;i<=n;i++)if(n%i===0)out.push(i);return out;};
let Euler=0, signs=0, left=0,right=0, profiles=0, commonF=0,trueShared=0,collisions=0;
for(const L of [1,2,6,27,42,65,210,315,6006])for(let n=1;n<=1000;n++){
 const S=pfs(L);
 const y=ds(n).reduce((z,d)=>z+(pfs(d).every(p=>S.includes(p))?mu(n/d):0),0);
 as(y===mu(n)*Number(gcd(n,L)===1),"exclude local support by exact convolution");Euler++;
}
for(const g of [1,3,7,33,77,165,21,105,245,1001,1729]){
 for(let D=1;D<=70;D++)for(const c0 of [1,2,3,15,17]){
  const E=Array.from({length:75},(_,i)=>i+1).filter(i=>D*i<=140&&gcd(D*i,2*5*c0)===1&&mu(D*i)!==0).map(i=>D*i);
  for(const em of E)for(const ev of [1,7,11,13,17,19,23,33,77]){
   if(gcd(em*ev,2*5*c0)!==1||gcd(em,ev)!==1||mu(ev)===0)continue;
   const C=g*c0*em*ev, G=pfs(g).filter(p=>mod(c0*em*ev*2*5,p)!==0);
   const P=pfs(g).filter(p=>mod(c0*2*5,p)!==0);
   const actual=G.reduce((z,p)=>z*(1-1/p),1);
   const f=e=>P.reduce((z,p)=>z*(e%p===0?(1-1/p)**(-1):1),1);
   near(actual,P.reduce((z,p)=>z*(1-1/p),1)*f(em)*f(ev));
   if(gcd(g,em*ev)>1)trueShared++;
   as(mu(em)===mu(em/D)*mu(D)*Number(gcd(em/D,D)===1),"packed Mobius");
   const exp=ds(D).reduce((z,s)=>z+(pfs(s).every(p=>P.includes(p))?pfs(s).reduce((a,p)=>a/(p-1),1)*mu(s)**2:0),0);
   near(f(D),exp);signs++;
   for(const Lm of ds(em/D))for(const av of ds(ev)){
    const q=10*c0;if(gcd(em,q)!==1||gcd(Lm,q)!==1)continue;
    const j1=em/(D*Lm),n1=5, m0=av*D*n1;
    if(gcd(j1,n1)!==1)continue;
    as(mod(m0*inv(em,q),q)===mod(av*n1*inv(mod(Lm*j1,q),q),q),"left rational");
    as(em*m0===D**2*Lm*av*j1*n1,"left exact quadratic index");left++;
   }
   for(const A of [1,7,11,21,49,121,343]){
    const ag=gcd(A,g),f0=gcd(A/ag,ev),ee=ev/f0,Ar=A/(ag*f0);
    if(gcd(Ar,em*c0)>1)continue;
    profiles++;if(f0>1)commonF++;
    for(const dd of ds(ee))for(const L of ds(ee/dd)){
      const j1=ee/(dd*L),n1=4,b=1,q=10*c0;
      if(gcd(n1,j1)>1||gcd(ee,q)!==1)continue;
      const v0=b*dd*n1;
      as(mod(v0*inv(ee,q),q)===mod(b*n1*inv(mod(L*j1,q),q),q),"right rational");
      as((g/ag)*ee*v0===(g/ag)*dd**2*L*b*j1*n1,"right exact quadratic index");right++;
    }
   }
  }
 }
}
// Primitive pairs at grouped D: pick one packed reduced fraction, demonstrate
// that congruence with integer determinant j fixes the other denominator mod the first.
for(const q of [31,37,42,67])for(let J=2;J<=16;J++)for(let L=2;L<=23;L++){
 let M=new Map();
 for(let j=J;j<=2*J;j++)if(gcd(j,q)===1)for(let n=L;n<=2*L;n++)if(gcd(n,j)===1){
  const x=mod(n*inv(j,q),q);
  const z=M.get(x)??[];
  z.push([j,n]);M.set(x,z);
 }
 for(const [x,z] of M)for(const [j,n] of z){
  const m=new Map();
  for(const [i,v] of z){
   const dt=j*v-i*n;
   as(dt%q===0,"exact packed determinant");
   const l=dt/q;
   as(mod(n*i+l*q,j)===0,"one denominator class");
   m.set(l,(m.get(l)??0)+1);collisions++;
  }
  as([...m.values()].every(x=>x<=3),"dyadic one-class bound");
 }
}
const d=1e8, smin=14764500, ks=50000, hs=27500, cap=28500000, bnd=44930000;
const a=2*smin-ks, debt=50778000, rhs=debt-a/5-bnd;
as(rhs===-47800&&Math.round((a-cap)*4/5)===783200,"exact cap and exponent");
const ga=3500000,eta=23500000,etaL=11750000;
as((4*ga+9*eta)/5>=bnd && ga+eta<=cap && eta<=25500000,"new attainable dyad");
as(ga+2*eta<51000000 && ga/2+3*eta/2-etaL/2<36250000,"outside old A-nonunit and both single-pool wings");
// At rational corners of c ∈ [.249611..., .285] the small/large-gcd gain uses the same d.
for(const c0 of [24961112,25000000,27000000,28500000]){
 const D=4*(a-c0)/5; as(D>0&&D/8<1360000&&D/8<7382250,"min branches");
 as(Math.abs((a-c0-D)/2-D/8)<1e-7,"left gain");
 as((2*smin-hs-c0-D)/2>D/8,"right gain");
}
as(Euler&&signs&&left&&right&&profiles&&commonF&&trueShared&&collisions,"nonvacuity");
console.log(JSON.stringify({Euler,signs,left,right,profiles,commonF,trueShared,collisions,exponentNumerator:rhs,denominator:d}));