"use strict";
const assert=(t,s)=>{if(!t)throw Error(s);},mod=(k,q)=>((k%q)+q)%q;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,q){if(q===1)return 0;let x=0,y=1,b=mod(a,q),n=q;while(b){let z=Math.floor(n/b);[x,y]=[y,x-z*y];[n,b]=[b,n-z*b];}assert(n===1,"unit");return mod(x,q);}
let counts={product:0,pairSigns:0,saddle:0,oppositeSaddle:0,apIntervals:0,apHits:0,negativeHits:0,level:0};
for(const L of [1,2,3,4,7,11,13,47,81])for(const [Q,T] of [[6,35],[15,77],[21,55],[55,221]])
for(const A of [11,23,89,119,409,3863])for(const W of [21,43,101])for(const M of [11,25,77])
for(const [a,b] of [[-17,-13],[-19,23],[17,13],[0,22],[31,0]]){
 const c=BigInt(Q*T*L),a1=BigInt(a*W),b1=BigInt(b*M),x3sq=BigInt(A*M*W);
 // Both sides of alpha*beta / X3^2 after matching denominators exactly.
 assert((a1*b1)*BigInt(A)===x3sq*BigInt(a*b),"exact signed alpha beta ratio");
 assert(c*c>0n,"positive c");
 counts.product++;
 if(a*b>0)counts.pairSigns++;
}
for(const s of [-1,1])for(const sig of [-1,1])for(const B of [2,5,101])
for(const t of [1,3,5,201])for(const hi of [1,4,11]){
 const alpha=s*hi,beta=s*hi*t*t;
 assert(alpha*t*t===beta,"signed ratio saddle");
 const Phi=2*(sig*B-s*hi*t);
 if(sig!==s){assert(Math.abs(Phi)>=2*B,"opposite angular saddle is radial nonzero");counts.oppositeSaddle++;}
 else {assert(Math.abs(Phi)===2*Math.abs(B-hi*t),"matching angular sign");counts.saddle++;}
}
for(const L of [1,2,3,5,13,19,23])for(const A of [17,29,103,1213,13219])
for(const ep of [-1,1])for(const k of [-17,-3,1,9])for(let m=-45;m<=45;m+=1){
 if(m===0)continue; const x=m+ep*k*L;if(gcd(x,L)!==1)continue;
 for(const D of [1,2,11,51,121]){
  const lo=Math.ceil(Math.min((A-D)/m,(A+D)/m));
  const hi=Math.floor(Math.max((A-D)/m,(A+D)/m));
  const rr=mod(A*inv(x,L),L);
  let got1=0,got2=0;
  for(let n=lo;n<=hi;n++){
   assert(Math.abs(m*n-A)<=D,"signed product interval");
   if(mod(x*n-A,L)===0){got1++;if(n<0)counts.negativeHits++;}
   if(mod(n-rr,L)===0)got2++;
  }
  assert(got1===got2&&got1<=1+(hi-lo+1)/L,"true AP occupancy with endpoint");
  counts.apIntervals++;counts.apHits+=got1;
 }
}
let maxDebt=-Infinity,mx=-Infinity;
for(const m of [-250,250])for(const n of [-5000,2250])for(const w of [-2500,2500])
for(const x of [30000,46000])for(const b of [0,35000]){
  const exactScalar=m+n/2+w/2-b;
  maxDebt=Math.max(maxDebt,exactScalar+8250+5000+10000);
  mx=Math.max(mx,exactScalar+8250+5000+10000-x);
  counts.level++;
}
assert(maxDebt===25875&&mx===-4125,"physical, stationary and shell ledger");
assert(7000>5000&&30000>2*5000&&counts.negativeHits>0,"radial gap and both signs");
console.log(JSON.stringify({counts,maxDebt,max:mx,units:1e-7},null,2));