
'use strict';
function ck(a,s){if(!a)throw Error(s);}
const mod=(a,m)=>((a%m)+m)%m;
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b];}return Math.abs(a);};
function inv(a,m){let x=1,y=0,b=m;a=mod(a,m);while(b){const d=(a-a%b)/b;[a,b]=[b,a-d*b];[x,y]=[y,x-d*y];}ck(a===1,'nonunit');return mod(x,m);}
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const scl=(a,s)=>[a[0]*s,a[1]*s];
const tab=new Map();
function kl(a,b,m){
 if(!tab.has(m)){
  let t=[];for(let j=0;j<m;j++)if(gcd(j,m)===1)t.push([j,inv(j,m)]);
  const trig=Array.from({length:m},(_,j)=>[Math.cos(2*Math.PI*j/m),Math.sin(2*Math.PI*j/m)]);
  tab.set(m,[t,trig]);
 }
 let real=0,im=0;const [u,trig]=tab.get(m);
 for(const [j,r] of u){const [x,y]=trig[mod(a*j+b*r,m)];real+=x;im+=y;}
 return [real,im];
}
function eq(a,b){ck(Math.hypot(a[0]-b[0],a[1]-b[1])<1e-8,'CRT Kloosterman');}

const e=(a,m)=>[Math.cos(2*Math.PI*mod(a,m)/m),Math.sin(2*Math.PI*mod(a,m)/m)];
const Q=15,T=77,R=21,P=55;
const ps=[2,3,5,11,13,17,19,23,29];
function primeFactors(n){let x=[];for(const p of ps)if(n%p===0)x.push(p);return x;}
function divisors(n){let x=[];for(let j=1;j<=n;j++)if(n%j===0)x.push(j);return x;}
function mu(n){let u=1;for(const p of ps)if(n%p===0){if(n%(p*p)===0)return 0;n/=p;u=-u;}ck(n===1,'factor support');return u;}
function verifyAux(E,F,m,v){
 let a=0;
 for(const t of divisors(gcd(E,F)))for(const h of divisors(gcd(m,F)))for(const j of divisors(gcd(v,E)))a+=mu(t)*mu(h)*mu(j);
 return a;
}
let exact=0,roots=0,epsProof=0,sharedG=0,excluded=0,cross=0,overlap=0,wrap=0,nowrap=0;
for(const [em,ev] of [[1,1],[1,2],[2,13],[13,2],[2,4],[13,13],[2,17],[17,19],[26,17],[26,13],[13,26],[1,13]])for(const g of [1,2,3,9,13,26])
for(const c0 of [1,2,5,9,13]) if(gcd(em*ev,Q*c0*T)===1&&gcd(g*c0,T)===1) {
 const qs=Q*c0,C=g*em*ev*c0,c=Q*C;
 for(const m0 of [1,2,3,7,13,17])for(const v0 of [1,2,3,5,13,19]){
  const masks=verifyAux(em,ev,m0,v0);
  const eqg=gcd(em,ev)===1&&gcd(m0,ev)===1&&gcd(v0,em)===1;
  ck(masks===Number(eqg),'cross masks');
  if(gcd(em,ev)>1)overlap++;
  if(gcd(m0,ev)>1||gcd(v0,em)>1)cross++;
  if(!eqg||gcd(m0*v0,c0)!==1){excluded++;continue;}
  const m=g*em*m0,v=g*ev*v0;
  ck(gcd(m,C)===g*em&&gcd(v,C)===g*ev,'gcd profile');
  const A=31; ck(gcd(A,C*Q)===1,'clean A unit');
  const gp=primeFactors(g).filter(p=>gcd(p,c0*Q)===1);
  let combined=1,left=1,right=1;
  for(const p of gp){
   if(gcd(p,em*ev)===1)combined*=1-1/p;
   if(gcd(p,em)===1)left*=1-1/p;
   if(gcd(p,ev)===1)right*=1-1/p;
  }
  // left*right drops a g-prime once on each affected side from a common base.
  let base=1; for(const p of gp)base*=1-1/p;
  ck(Math.abs(combined-left*right/base)<1e-10,'g0 factorization');
  if(gcd(g,em*ev)>1)sharedG++;
  if(c>5000)continue;
  for(const eps of [-1,1])for(const k of [-2,1]){
   const u=-1;
   const karg=-eps*k*inv(P,R), uarg=-inv(u,Q);
   const commonPhase=mul(e(karg*m,R),e(uarg*v,Q));
   let split=[0,0];
   for(let x=1;x<qs;x++)if(gcd(x,qs)===1){
    const y=mod(x*em*inv(ev,qs),qs);
    const before=e(m0*inv(ev,qs)*x+(A*v0)*inv(T*em*x,qs),qs);
    const after=mul(e(m0*y*inv(em,qs),qs),e(A*v0*inv(T*ev*y,qs),qs));
    const withk=mul(after,mul(e(karg*g*em*m0,R),e(uarg*g*ev*v0,Q)));
    eq(withk,mul(before,commonPhase));
    split=[split[0]+withk[0],split[1]+withk[1]];roots++;
   }
   const raw=mul(kl(m,A*v*inv(T,c),c),commonPhase);
   eq(raw,scl(split,g*combined*mu(em*ev)));exact++;epsProof++;
  }
 }
}
// Verify packed fractions after independent cross-mask divisibilities and
// all rational wrap ranges (the proof bounds the corresponding fibres).
for(const q of [15,30,77])
for(const D of [3,7,11])for(const M of [2,4,11])
for(const a of [1,2,3])for(const l of [1,2,3])if(gcd(a*l,q)===1){
 const pairs=[];
 for(let e0=D;e0<=2*D;e0++)if(gcd(e0,q)===1)
 for(let m0=1;m0<=M;m0++)if(gcd(m0,e0)===1)pairs.push([m0,e0]);
 for(const [n,e0] of pairs) for(const [n2,e2] of pairs){
  const A=mod(a*n*inv(l*e0,q),q),B=mod(a*n2*inv(l*e2,q),q);
  const dd=n*e2-n2*e0;
  ck((A===B)===(dd%q===0),'packed fraction');
  if(A===B&&dd!==0)wrap++;
  if(A===B&&dd===0)nowrap++;
 }
}
ck(wrap>0&&nowrap>0&&sharedG>0&&overlap>0&&cross>0,'nonvacuity');
// independent conservative rational endpoints, units 1/(4*10^7)
let maxRoot=-Infinity,maxW=-Infinity,maxSecondWrap=-Infinity,maxFirstSlope=-Infinity,vertices=0;
for(const sig of [1476450,1476550])for(const g of [272000,282500])
for(const w of [-2500,2500])for(const z of [-2500,2500])
for(const m of [-250,250])for(const n of [-5250,2500]){
 const root=14*sig-2*g+2*(w+z-m-n);
 const first=6*sig-20000000-2*g+2*(w-z+m-n);
 const second=2*sig-20000000+2*g+2*(z-m-w+n);
 maxRoot=Math.max(maxRoot,root);maxFirstSlope=Math.max(maxFirstSlope,first);
 maxSecondWrap=Math.max(maxSecondWrap,second+4*3880000);vertices++;
}
maxW=maxRoot+14500+120000-8*2550000;
ck(maxRoot===20148700&&maxFirstSlope===-11663700&&maxSecondWrap===-946400&&maxW===-116800,'exact scaled corners');
console.log({exact,roots,sharedG,excluded,cross,overlap,wrap,nowrap,vertices,maxRoot,maxFirstSlope,maxSecondWrap,maxW,denom:40000000});
