"use strict";
const assert=(x,t)=>{if(!x)throw Error(t);},mod=(a,q)=>((a%q)+q)%q;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,q){if(q===1)return 0;let x=0,y=1,b=mod(a,q),n=q;while(b){let z=Math.floor(n/b);[x,y]=[y,x-z*y];[n,b]=[b,n-z*b];}assert(n===1,"unit");return mod(x,q);}
let counts={locks:0,nontrivialG:0,mixedPrimePower:0,negativeX:0,phase:0,wrongSign:0,comb:0,wrongComb:0,normal:0};
for(const [r,p,t1,t2] of [[2,3,5,7],[3,5,2,7],[7,2,5,3]])for(const ep of [-1,1])
for(const g of [1,11,13,121])for(const L1 of [1,2,5,7,11,13])for(const A1 of [1,17,19,23])
for(const k of [-29,1,29]){
 const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T,c1=N*L1,L=g*L1,c=g*c1,A=g*A1,i=P*inv(P,R);
 assert(gcd(g,N)===1&&gcd(k,A*N)===1,"actual units");
 for(let X1=1;X1<c1;X1+=49){
  if(gcd(X1,c1)!==1)continue;
  const X=g*X1,chi=mod(X1-ep*k*L1*i,c1);
  for(const z of [0,1,2,Q-1])for(const lift of [-1,0,1]){
   const m1=chi+lift*c1,m0=g*m1,eta=mod(A1*inv(X1,c1)+T*L*z,c1),n0=eta+lift*c1;
   const x=m0+ep*k*L,y=m0;
   assert(mod(X-m0-ep*k*L*i,c)===0,"unscaled first lock");
   assert(mod(X*n0-A-T*L*z*X,c)===0,"unscaled second lock");
   assert(gcd(X,c)===g&&gcd(x,L)===g,"true gcd");
   const E=(x*n0-A)/L,F=(y*n0-A)/L,u=mod(T*z,Q);
   assert(Number.isInteger(E)&&Number.isInteger(F),"integer divided carriers");
   assert(mod(E,t1)===0&&mod(F,t2)===0&&mod(E-u*x,r)===0&&mod(F-u*y,p)===0,"actual four flags");
   if(x<0)counts.negativeX++;
   if(g>1)counts.nontrivialG++;
   if(gcd(g,L1)>1)counts.mixedPrimePower++;
   counts.locks++;
   for(const n of [-17,1,19])for(const D1 of [-13,2,11]) {
      const actual=mod(chi*n+eta*D1,c1);
      const expected=mod(X1*n+A1*inv(X1,c1)*D1-ep*k*inv(P,R)*n*(c1/R)+g*D1*z*(c1/Q),c1);
      assert(actual===expected,"signed full inverse phase");
      if(mod(-chi*n-eta*D1,c1)!==expected)counts.wrongSign++;
      counts.phase++;
      // The actual D index is g*D1, not D1.
      for(const h of [-2,-1,1,2]){
       const a=mod(g*D1-ep*T*h,Q),b=mod(D1-ep*T*h,Q);
       const orbit=Q/gcd(a,Q);
       assert((orbit===1)===(a===0),"normal finite comb orthogonality");
       if((a===0)!==(b===0))counts.wrongComb++;
       counts.comb++;
      }
   }
   for(const W of [17,31])for(const M of [23,59]){
    assert(BigInt(W*M)*BigInt(g)*BigInt(c1)===BigInt(W*M)*BigInt(c),"algebraic WM reversal");
    assert(BigInt(A)*BigInt(g)*BigInt(c1)**2n===BigInt(A1)*BigInt(c)**2n,"literal Bessel argument scaling");
    counts.normal++;
   }
  }
 }
}
assert(counts.nontrivialG>0&&counts.mixedPrimePower>0&&counts.negativeX>0&&counts.wrongSign>0&&counts.wrongComb>0,"nonvacuous reverse checks");
console.log(JSON.stringify(counts,null,2));