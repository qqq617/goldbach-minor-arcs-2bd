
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

const Q=15,T=77;
let cases=0,zero=0,partial=0,qshared=0,qsaturated=0,aShorter=0,both=0,endpoints=0;
const primes=[2,3,5,13,17];
const Cs=[8,16,9,27,25,4*13,8*13,2*9,4*25,9*5,8*3,4*9*5,2*13*17];
for(const C of Cs)for(const m of [1,2,3,4,5,6,8,9,10,12,13,18,25,26,27,30,39,45,52,90,C,2*C]){
 const d=gcd(m,C); let d0=1;
 for(const ell of primes){
  let z=C,a=1;while(z%ell===0){z/=ell;a*=ell;}
  if(Q%ell!==0 && d%a===0)d0*=a;
 }
 const d1=d/d0,qq=Q*C, c1=qq/d0, c2=qq/d;
 ck(Number.isInteger(c2)&&gcd(c1,d0)===1&&d1*d0===d,'unique divisor split');
 ck(gcd(m/d,C/d)===1,'residual m unit');
 if(d0*d1>1&&d0>1&&d1>1)both++;
 if(d1>1&&gcd(d1,Q)===1)partial++;
 if(gcd(d1,Q)>1){
  qshared++;
  if([3,5].some(p=>C%p===0 && (C/d)%p!==0 && d1%p===0))qsaturated++;
 }
 for(const A of [1,2,4,13,17])for(const v of [1,2,3,4,5,9,10,13,15,27,39,65]){
  const S=kl(m,(A*v)*inv(T,qq),qq);
  if((A*v)%d1){
   eq(S,[0,0]);zero++;
  }else{
   if(d1>1&&gcd(A,d1)>1 && v%d1!==0)aShorter++;
   const rr=mul(kl(0,A*v,d0),kl(m/d,((A*v)/d1)*inv(T*d0,c2),c2));
   eq(S,scl(rr,d1));
  }
  cases++;
 }
}
for(const d1 of [1,2,3,4,6,8,9,13,27,36])for(const A of [1,2,4,13]){
 const d=d1/gcd(A,d1);
 for(const lim of [.25,.7,1,1.35,2.1,8.7,31.9]) {
  let n=0;for(let v=1;v<=lim;v++)if((A*v)%d1===0)n++;
  ck(n===Math.floor(lim/d)&&n<=lim/d,'true nonzero v progression');
  endpoints++;
 }
}
ck(partial>0&&qshared>0&&qsaturated>0&&aShorter>0&&both>0&&zero>0,'all nontrivial subcases');
console.log({cases,zero,partial,qshared,qsaturated,aShorter,both,endpoints});
