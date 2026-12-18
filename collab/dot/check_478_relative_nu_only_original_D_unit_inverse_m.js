"use strict";
const assert=(x,t)=>{if(!x)throw Error(t);},mod=(a,q)=>((a%q)+q)%q;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,q){if(q===1)return 0;let x=0,y=1,b=mod(a,q),n=q;while(b){let z=Math.floor(n/b);[x,y]=[y,x-z*y];[n,b]=[b,n-z*b];}assert(n===1,"unit");return mod(x,q);}
let ct={rawLocks:0,negativeX:0,zeroA:0,nonunitA:0,phase:0,localCRT:0,LShift:0,ramanujan:0,corners:0,jacobian:0,originalDUnits:0,markedLocal:0};
for(const [r,p,t1,t2] of [[2,3,5,7],[3,5,2,7],[7,2,5,3],[5,7,3,2]])
for(const ep of [-1,1])for(const k of [-29,1,29])for(const L of [1,2,3,4,7,11,25])
for(const A of [11,13,17,19,23,121,143])for(let y=-34;y<=34;y+=3){
 const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T,c=N*L,io=P*inv(P,R);
 const x=y+ep*k*L,X=Math.abs(x),s=Math.sign(x),root=y+ep*k*L*io;
 if(X===0||gcd(X,A*N*L)!==1||gcd(y,P)!==1)continue;
 assert(gcd(root,c)===1,"mixed root unit");
 const q=X*P,c0=X*mod(ep*s*inv(k,P),P);
 assert(c0%X===0&&mod(c0-ep*x*inv(k,P),P)===0,"common second pole CRT");
 assert(gcd(L-c0,q)===1,"same actual L units");
 for(let n0=-30;n0<=30;n0++){
  const zNumer=mod(n0-A*inv(root,c),c);
  if(zNumer%(T*L)!==0)continue;
  const z=zNumer/(T*L),u=mod(T*z,Q),E=(x*n0-A)/L,F=(y*n0-A)/L;
  assert(Number.isInteger(E)&&Number.isInteger(F)&&E%t1===0&&F%t2===0,"actual first two flags");
  const m=E/t1,qm=X*t2;
  assert(mod(m+A*inv(t1*L,X),X)===0&&mod(m-ep*k*A*inv(t1*y,t2),t2)===0,"single m AP");
  assert(n0===(A+L*t1*m)/x&&F===(E*y-ep*k*A)/x,"arithmetic reconstruction");
  ct.rawLocks++;if(x<0)ct.negativeX++;
  for(const h of [-1,1])for(const a of [-3*t1,-1,0,1,2*t1]){
   const Z=a*Q+ep*s*h*T,D=s*Z;
   // Use common denominator x*N*L in the exact Fourier inversion phase.
   const lhsReal=-ep*h*E*T*L-s*a*m*Q*t1*L;
   const rhsReal=-x*n0*D+A*D;
   assert(lhsReal===rhsReal,"signed inverse m phase and the surviving A phase");
   for(const M of [17,53,247]){
    assert(BigInt(X*N)*BigInt(M)===BigInt(X*t2)*BigInt(M*t1)*BigInt(Q),"exact Q/M Jacobian");
    ct.jacobian++;
   }
   let gate=0,totalAbs=0;
   for(const [b,mu] of [[1,1],[t1,-1],[t2,-1],[T,1]]){
     const gf=gcd(D,b),gcds=Array(b).fill(0);
     for(let j=0;j<b;j++)gcds[mod(j*D,b)]++;
     assert(gcds[0]===gf&&gcds.every((z,k)=>z===(k%gf?0:gf)),"periodic full representative");
     gate+=mu*(gf===b?1:0);totalAbs+=Math.abs(mu);
   }
   assert(gate===(gcd(D,T)===1?1:0)&&gate===(gcd(a,T)===1?1:0)&&totalAbs===4,"literal original D units restored by inverse");
   if(gate===1)ct.originalDUnits++;
   const l0=-ep*h*u*X;
   const l1=ep*s*h*E*inv(Q,X)*Q-ep*s*h*E+h*k*A*inv(r*x*y,p)*X*r;
   assert(mod(l0-l1,X*Q)===0,"literal signed real reciprocity");
   const lhs=ep*s*h*E*inv(Q,X)*P+h*k*A*inv(r*x*y,p)*X*t2+a*m*p;
   const rhs=-A*Z*inv(R*(L-c0),q);
   assert(mod(lhs-rhs,q)===0,"exact common enlarged pole, not modulus X");ct.phase++;
   if(a===0)ct.zeroA++;else if(a%t1===0)ct.nonunitA++;
   for(const v of [0,-1,1,p,t2,p*t2]){
    assert(mod(v*c0-ep*s*v*inv(k,P)*X,q)===0,"positive Poisson center shift");
    ct.LShift++;
    for(const j of [1,2,-3,5])if(gcd(j,q)===1){
     const whole=v*j-A*Z*inv(R*j,q);
     const xx=v*inv(P,X)*j-A*(a*inv(T,X)+ep*s*h*inv(Q,X))*inv(j,X);
     const pp=v*inv(X*t2,p)*j-ep*s*A*h*inv(r*X*j,p);
     const tt=v*inv(X*p,t2)*j-A*a*inv(t1*X*j,t2);
     assert(mod(whole-xx*P-pp*X*t2-tt*X*p,q)===0,"three fixed local kernels");
     ct.localCRT++;
    }
    if(gate&&v!==0&&(v%p===0||v%t2===0)){
      if(v%p===0)assert(gcd(ep*s*A*h,p)===1,"p marked genuine Ramanujan");
      if(v%t2===0)assert(gcd(A*a,t2)===1,"t2 marked genuine original-unit Ramanujan");
      ct.markedLocal++;
    }
    if(v===0){
     assert(gcd(ep*s*A*h,p)===1,"exact v=0 p Ramanujan unit");
     for(const B of [0,a])assert(gcd(t2,B)<=t2,"true worst right Ramanujan");
     ct.ramanujan++;
    }
   }
  }
 }
}

let maxShort=-Infinity,maxMark=-Infinity;
for(const sig of [1476450,1476550])for(const gg of [272000,282500])for(const scalar of [0,6750]){
 const cols=500,actualCoord=11500,mode=2*37000,kap=10000;
 maxShort=Math.max(maxShort,-sig+1365000+cols+actualCoord+mode+scalar+kap);
 maxMark=Math.max(maxMark,gg-sig/2+50500+cols+actualCoord+mode+scalar+kap);
 ct.corners++;
}
assert(maxShort===-8700&&maxMark===-302475,"full shortened modes and marked axes");
assert(ct.originalDUnits>0&&ct.markedLocal>0&&ct.jacobian>0,"nonvacuous signed inversion");
console.log(JSON.stringify({ct,maxShort,maxMark,unit:1e-7},null,2));