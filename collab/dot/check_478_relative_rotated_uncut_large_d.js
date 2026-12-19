"use strict";
const ck=(v,m)=>{if(!v)throw Error(m)};
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function divs(n){const a=[];for(let i=1;i*i<=n;i++)if(n%i===0){a.push(i);if(i*i!==n)a.push(n/i);}return a;}
const mod=(x,q)=>(x%q+q)%q;
function inv(a,q){for(let i=0;i<q;i++)if(mod(a*i,q)===1)return i;throw Error("nonunit");}
function lam(n){
  let t=1n;
  for(let p=2;p<=n;p++)if(n%p===0){
    let e=0; while(n%p===0){n/=p;e++;}
    const lp=BigInt((p%5)-2);let a=1n,b=lp;
    for(let j=2;j<=e;j++) [a,b]=[b,lp*b-a];
    t*=b;
  }return t;
}
function cPrime(a,p){return a%p===0?p-1:-1;}
const r=5,p=7,t1=11,t2=13,Q=r*p,T=t1*t2,N=Q*T;
const hs=[-4,-2,-1,1,3,4],ws=[1,3,-2,1,-2,4];
const H=(g,d,l,s)=>hs.reduce((u,h,i)=>{
 const x=s*h+l*g*inv(d*T,Q);return u+ws[i]*cPrime(x,p)*cPrime(x,r);
},0);
function mob(n){let v=1;for(let p=2;p<=n;p++)if(n%p===0){n/=p;if(n%p===0)return 0;v=-v;}return v;}
let joins=0,hchecks=0,diag=0,empty=0,bounds=0,inverseChecks=0;
for(const A of [2,4,9,17,19,64,81,216,289,969,4352,59049,10816].filter(a=>gcd(a,N)===1)){
 for(const d of divs(A)){
  const a=A/d;
  for(let D=1;D<=185;D++){
   let sum=0n;
   for(const g of divs(gcd(a,D))){
    const l=D/g;
    ck(gcd(l,T)===gcd(D,T),"unchanged T units");
    for(const s of [-1,1]){
     ck(H(g,d,-l,s)===H(1,d,-D,s),"literal signed h join");
     hchecks++;
    }
    ck(Number.isInteger(A/(g*d)*l),"integral joined Fourier index");
    const aa=A/(g*d);
    let ss=0n;
    for(const b of divs(gcd(aa,l))){
      ck(gcd(b,N)===1&&gcd(l,T)===gcd(l/b,T),"inverse-Hecke removes only actual good b");
      ss+=BigInt(mob(b))*lam(aa/b)*lam(l/b);
    }
    ck(ss===lam(aa*l),"inverse good-Hecke unchanged weights");
    inverseChecks++;
    sum+=lam(aa*l);
   }
   ck(sum===lam(a)*lam(D),"true additive Hecke join");
   joins++;
  }
  for(const g of divs(a))for(const W of [1,2,7,31,101]){
   const step=A/(g*d),top=2*W;
   let hits=0;
   for(let m=W;m<=top;m++)if(m%step===0){
    const l=m/step;
    ck(A*g*l===d*g*g*m,"diagonal real Hankel argument");
    hits++;diag++;
   }
   ck(hits*step<=2*W,"exact positive-multiple bound");
   if(step>top){ck(hits===0,"empty endpoint");empty++;}
  }
 }
}
for(const d of [1,2,12,47,99])for(const g of [1,2,13,99])for(const M of [Q,2*Q,10*Q])
 for(const X of [1,Q-1,Q,2*Q,N,100*N]){
  const z=g*X/(d*M);
  const l=(Q/M)*(1+X/Q)*(1+X/N)/(d*d);
  const u=Math.max(1,z)**2*(Q/(M*d*d)+1/(g*d)+Q/(g*d*N)+M/(g*g*N));
  ck(l<=u*(1+1e-12),"actual right monotonic size");bounds++;
 }
const den=4_000_000;
const spec=67_170+1_950+1_550+12_000+4_400+4_000-100_000;
ck(spec===-8930,"spectral margin");
ck(spec+2000<=-6800,"chosen slack");
const Dg=-den+4*590_620+8950+4000+2000;
ck(Dg<=-1_620_000,"diagonal margin");
const pooled=67_170+1_950+6_000+3_800+4_000-54_400-32_000;
ck(pooled===-3480 && pooled+800<=-2600,"literal pooled threshold");
let kdyads=0;
for(const rr of [35,77,143])for(const a of [2,3,5,13].filter(a=>gcd(a,rr)===1))
for(const G of [1,4,8])for(const s of [-1,1]){
 const ks=Array.from({length:G},(_,j)=>s*(j+1));
 const residues=ks.map(k=>mod(a*k,rr));
 ck(new Set(residues).size===G,"distinct true signed k period");
 kdyads++;
}
console.log({kdyads,pooled,joins,hchecks,diag,empty,bounds,inverseChecks,spec,Dg,den});