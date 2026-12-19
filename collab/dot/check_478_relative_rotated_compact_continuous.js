"use strict";
function subsets(ps){return Array.from({length:1<<ps.length},(_,m)=>{let q=1,mu=1;for(let j=0;j<ps.length;j++)if(m>>j&1){q*=ps[j];mu=-mu;}return {q,mu};});}
function phi(x){let n=x,r=x;for(let p=2;p*p<=n;p++)if(n%p===0){r=r/p*(p-1);while(n%p===0)n/=p;}return n>1?r/n*(n-1):r;}
let levelCases=0,densityCases=0,xiCases=0,gramCases=0,axisCases=0;
for(const ps of [[2,3,5,7],[3,5,7,11],[11,13,17,19]]){
 const N=ps.reduce((a,b)=>a*b),subs=subsets(ps);
 for(const row of subs){
  const e=row.q,q=N*e;let primitive=0,basis=0;
  for(const c0 of subs) if(e%c0.q===0){
   const c=c0.q,old=q/(c*c),charCount=ps.filter(p=>c%p===0).reduce((a,p)=>a*(p-2),1);
   if(!Number.isInteger(old))throw Error("conductor");
   primitive+=charCount;
   let lifts=1;
   for(const p of ps)lifts*=old%(p*p)===0?3:old%p===0?2:1;
   basis+=charCount*lifts; densityCases++;
  }
  const cuspCount=ps.reduce((a,p)=>a*(e%p===0?p+1:2),1);
  if(primitive!==phi(e)||primitive>e||basis!==cuspCount)throw Error("primitive pair density");
  levelCases++;
 }
 for(let xi=-90;xi<=90;xi++) if(xi){
  let f=0;
  for(const row of subs){
   const e=row.q, c=N*Math.abs(xi), q=N*e;
   if(Number(xi%e===0)!==Number(c%q===0))throw Error("level condition");
   if(c%q===0)f+=row.mu;
  }
  if(f!==Number(ps.every(p=>xi%p!==0)))throw Error("xi unit IE");
  xiCases++;
 }
}
for(const p of [3,11,37,101])for(const ell of [1,2])for(const phi0 of [0,.3,1,1.7])for(let i=0;i<=ell;i++)for(let j=0;j<=ell;j++){
 let a=0,b=0;
 for(let r=0;r<=ell;r++){
  const weight=r>0&&r<ell?1-1/p:1;
  const x=Math.abs(i-r),y=Math.abs(j-r),amp=weight*p**(-(x+y)/2);
  a+=amp*Math.cos(phi0*(x-y));b+=amp*Math.sin(phi0*(x-y));
 }
 const d=Math.abs(i-j);
 const expected=d===0?1+1/p:d===1?2*Math.cos(phi0)/Math.sqrt(p):(1+2*Math.cos(2*phi0)-1/p)/p;
 if(Math.abs(a-expected)>1e-11||Math.abs(b)>1e-11)throw Error("Young exact local gram");
 gramCases++;
}
// Integer-character model for full D real inversion: the true x supports
// only positive m, including for xi<0 since the beta and D phase reverse together.
for(const sg of [-1,1])for(const grid of [11,13,17])for(const x of [1,2,3])for(const m of [-4,-2,-1,0,1,2,3,4]){
 let re=0,im=0;
 for(let D=0;D<grid;D++) {
  const angle=2*Math.PI*sg*(x-m)*D/grid;
  re+=Math.cos(angle);im+=Math.sin(angle);
 }
 if(Math.abs(re-grid*Number(x===m))>1e-9||Math.abs(im)>1e-9)throw Error("axis");
 axisCases++;
}
// Compare the true nonzero signed h windows for every right lift, including
// exponents two and empty short-aperture endpoints. A is a true N-unit.
let rightWindows=0,rightRows=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[5,11,7,17]]) {
 const Q=r*p,T=t1*t2,N=Q*T,A=2;
 for(const {q:e} of subsets([r,p,t1,t2])) {
  const level=N*e;
  for(let beta=1;beta<=Q*Q;beta++)if(level%beta===0&&(Q*Q)%beta===0) {
   const s=[r,p].filter(x=>beta%x===0).reduce((a,b)=>a*b,1);
   if(Math.sqrt(beta)>s+1e-9)throw Error("old harmonic ratio");
   for(const H of [1,2,3,5,11,20,45])for(const eps of [-1,1]) {
    let nh=0;
    for(let h=-H;h<=H;h++)if(h) {
     let found=false;
     for(let lambda=-12;lambda<=12;lambda++) if(lambda%t1&&lambda%t2) {
       const L=lambda*Q-eps*h*T;
       if(L===0||L%t1===0||L%t2===0)throw Error("right mixed T unit");
       if(A*L%beta===0) {
        if(L%beta!==0||h%s!==0)throw Error("right old divisor");
        found=true;
       }
       rightRows++;
     }
     if(found)nh++;
    }
    if(nh>2*Math.floor(H/s)||Math.sqrt(beta)*nh>2*H+1e-9)throw Error("old h aperture");
    rightWindows++;
   }
  }
 }
}
const denominator=4000000, rawContinuous=147655*10-2000000-27200*2, withFixedLoss=rawContinuous+1550+550+200+14800;
if(rawContinuous!==-577850||withFixedLoss!==-560750)throw Error("continuous scale");
const result={levelCases,densityCases,xiCases,gramCases,axisCases,rightWindows,rightRows,denominator,rawContinuous,withFixedLoss};
if(typeof text==="function")text(result);else console.log(result);
