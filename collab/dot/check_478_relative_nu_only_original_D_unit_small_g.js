"use strict";
const assert=(x,t)=>{if(!x)throw Error(t);},mod=(a,q)=>((a%q)+q)%q;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,q){if(q===1)return 0;let x=0,y=1,b=mod(a,q),n=q;while(b){let z=Math.floor(n/b);[x,y]=[y,x-z*y];[n,b]=[b,n-z*b];}assert(n===1,"unit");return mod(x,q);}
function divs(g){const d=[];for(let k=1;k*k<=g;k++)if(g%k===0){d.push(k);if(k*k!==g)d.push(g/k);}return d;}
function mobius(n){let m=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;if(n%p===0)return 0;m=-m;}return n>1?-m:m;}
const ct={raw:0,negativeX:0,sieve:0,overlapPrime:0,missingPrime:0,artificialL:0,realPhase:0,finitePole:0,jLift:0,local:0,units:0,jac:0,corners:0};
for(const [r,p,t1,t2] of [[2,3,5,7],[3,5,2,7]])
for(const s of [-1,1])for(const ep of [-1,1])for(const k of [-29,1])
for(const g of [11,13,121,143])for(const X1 of [1,11,13,17,121])
for(const A1 of [1,19])for(const L of [1,2,11,13,22,23,121]){
 const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T,A=g*A1,X=g*X1,x=s*X,y=x-ep*k*L,q=X1*P;
 if(gcd(A1,X1)!==1||gcd(L,X1)!==1||gcd(y,P)!==1)continue;
 assert(gcd(A,X)===g&&gcd(g,N*k)===1,"g exact and units");
 const ds=divs(g).filter(j=>gcd(j,X1)===1),pass=ds.reduce((a,j)=>a+(L%j===0?mobius(j):0),0);
 assert(pass===(gcd(L,X)===1?1:0),"missing g-prime sieve with overlaps");
 if(gcd(g,X1)>1)ct.overlapPrime++;
 if(ds.length>1)ct.missingPrime++;
 if(gcd(L,X)!==1)ct.artificialL++;
 ct.sieve++;
 const c0=X1*mod(ep*s*g*inv(k,P),P);
 assert(c0%X1===0&&mod(c0-ep*x*inv(k,P),P)===0&&gcd(L-c0,q)===1,"actual compatible pole on artificial extension");
 const ax=mod(-A1*inv(t1*L,X1),X1),at=mod(ep*k*A1*inv(t1*y,t2),t2);
 const mstar=ax+X1*mod((at-ax)*inv(X1,t2),t2);
 for(const lift of [-1,0,1]){
  const m=mstar+lift*X1*t2,n0=(A1+L*t1*m)/(s*X1),E=g*t1*m;
  assert(Number.isInteger(n0)&&x*n0-A===L*E,"exact signed m progression");
  const F=(E*y-ep*k*A)/x;
  assert(Number.isInteger(F)&&F%t2===0&&F===E-ep*k*n0,"t2 real flag");
  const u0=mod(E*inv(x,r),r),u1=mod(F*inv(y,p),p),u=u0+r*mod((u1-u0)*inv(r,p),p);
  ct.raw++;if(x<0)ct.negativeX++;
  for(const h of [-1,1])for(const a of [-3,-1,0,1,3]){
   const Z=a*Q+ep*s*h*T,D=s*Z;
   const lreal=-ep*h*t1*m*T*L-s*a*m*Q*t1*L;
   const rreal=-s*X1*n0*D+A1*D;
   assert(lreal===rreal,"signed exact inverse phase after g division");ct.realPhase++;
   for(const M of [13,29,43]) {
    assert((X1*N)*M===(M*t1*X1*t2)*Q,"exact Q/M");
    ct.jac++;
   }
   const minusH=-ep*h*u*X1,recip=ep*s*h*t1*m*inv(Q,X1)*Q-ep*s*h*t1*m+h*k*A1*inv(r*s*X1*y,p)*X1*r;
   assert(mod(minusH-recip,X1*Q)===0,"signed h reciprocity with g reduction");
   const phase=ep*s*h*t1*m*inv(Q,X1)*P+h*k*A1*inv(r*s*X1*y,p)*X1*t2+a*m*p;
   assert(mod(phase+A1*Z*inv(R*(L-c0),q),q)===0,"correct enlarged pole after g");
   ct.finitePole++;
   const unitD=gcd(D,T)===1;assert(unitD===(gcd(a,T)===1),"retained original D units at actual inverse sample");
   if(unitD)ct.units++;
   for(const j of ds)if(L%j===0&&mobius(j)!==0){
    assert(gcd(j,q)===1,"j unit at exact completed period");
    const cp=mod(c0*inv(j,q),q);
    assert(gcd(L/j-cp,q)===1,"actual shifted ell unit");
    for(const v of [-1,0,1,p,t2]){
     assert(mod(v*cp-ep*s*g*v*inv(j*k,P)*X1,q)===0,"full g,j signed shift");
     ct.jLift++;
     for(const w of [1,2,-7])if(gcd(w,q)===1){
      const z=v*w-A1*Z*inv(j*R*w,q);
      const xx=v*inv(P,X1)*w-A1*inv(j*w,X1)*(a*inv(T,X1)+ep*s*h*inv(Q,X1));
      const pp=v*inv(X1*t2,p)*w-ep*s*A1*h*inv(j*r*X1*w,p);
      const tt=v*inv(X1*p,t2)*w-A1*a*inv(j*t1*X1*w,t2);
      assert(mod(z-xx*P-pp*X1*t2-tt*X1*p,q)===0,"all signed local phased kernels");ct.local++;
     }
    }
   }
  }
 }
}
let maxShort=-Infinity,maxMark=-Infinity;
for(const sig of [1476450,1476550])for(const g of [272000,282500])for(const scale of [0,6750]){
 const aux=12000+74000+scale+10000;
 maxShort=Math.max(maxShort,-sig+1365000+aux);
 maxMark=Math.max(maxMark,g-sig/2+50500+aux);ct.corners++;
}
assert(-1476450+34425+30000+40000+500===-1371525,"compressed equality height");
assert(maxShort===-8700&&maxMark===-302475,"strict margins inherited");
assert(ct.overlapPrime>0&&ct.missingPrime>0&&ct.artificialL>0&&ct.negativeX>0&&ct.jLift>0&&ct.units>0,"nonvacuous signed sieve checks");
console.log(JSON.stringify({ct,maxShort,maxMark,units:1e-7},null,2));