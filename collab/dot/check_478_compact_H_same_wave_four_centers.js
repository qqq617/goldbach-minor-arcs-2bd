// Standalone V8/Node checks; leave text aliases compatible with the V8 tool.
const inv=(a,m)=>{let b=m,u=1,v=0;a=((a%m)+m)%m;while(b){const q=Math.floor(a/b);[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}if(a!==1)throw Error('inv');return ((u%m)+m)%m};
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
const md=(a,m)=>((a%m)+m)%m;
const ck=(x)=>{if(!x)throw Error('mismatch')};
let twoShear=0,twoShearNonUnit=0; let rows=0, shared=0, nonunitK=0, nonA=0, neutral=0, moving=0, reciprocal=0, phaseSigns=0;
for (const [r,p,t1,t2] of [[3,5,7,11],[5,3,11,7],[11,5,3,7],[7,11,5,3]]) {
 const Q=r*p,T=t1*t2,R=r*t1,N=Q*T;
 for(const C of [2,4,8,13,2*r,2*t1,r*r,t1*t1,r*t1]) for(const k of [-13,-8,-2,1,2,8,13]) {
  if(gcd(k,N)>1||gcd(C,p*t2)>1)continue;
  for(const A of [1,2,4,13,2*C,C+1]) {
   if(gcd(A,N)>1)continue;
   for(const s of [-1,1]) for(let d=-18;d<=19;d++) {
    const c=R*C,w=d-s*C*inv(k,R);
    if(gcd(w,c)>1)continue;
    const a=A*inv(w,c),K=k*d-s*C,U0=md(A*inv(d,C),C);
    const V0=k*(d*U0-A)/C-s*U0;
    ck(Number.isInteger(V0));
    const U=x=>U0+C*x,V=x=>V0+K*x;
    const ur=md(-V0*inv(K,r),r),up=md(-U0*inv(C,p),p);
    const vt=md(-V0*inv(K,t1),t1),ut=md(-U0*inv(C,t2),t2);
    const crt=(x,b,y,e)=>x+b*md((y-x)*inv(b,e),e);
    const uQ=crt(ur,r,up,p),vT=crt(vt,t1,ut,t2);
    for(let tau=-5;tau<=5;tau++) {
     ck(C*V(tau)-K*U(tau)===-k*A);
     ck((md(U(tau)-a,t1*C)===0)===(md(V(tau),t1)===0));
     ck((md(tau-vT,T)===0)===(md(U(tau),t2)===0&&md(V(tau),t1)===0));
     for(let j=-7;j<=7;j++){
      ck((md(U(tau+j)-a,r*C)===0)===(md(V(tau+j),r)===0));
      const raw=md(U(tau)-a,t1*C)===0&&md(U(tau),t2)===0&&md(U(tau+j)-a,r*C)===0&&md(U(tau+j),p)===0;
      const wave=md(tau-vT,T)===0&&md(tau+j-uQ,Q)===0;
      ck(raw===wave); rows++; if(gcd(C,R)>1)shared++;if(gcd(k,C)>1)nonunitK++;if(gcd(A,C)>1)nonA++;if(wave)moving++;
     }
     // Exact reciprocal phase modulo 1, multiplied by the common denominator rp C.
     for(let h=-Math.min(r,p)+1;h<Math.min(r,p);h++) {
      if(!h)continue;
      ck(md(s*h*(C*(uQ-tau)-p*A*inv(p*w,r*C)+U(tau)),r*p*C)===0);
      reciprocal++;
     }
    }
    // Finite IE of both neutral frequencies, with the exact reduced residue.
    for(let l=-19;l<=19;l++) {
     let scale=0;
     for (const [eta,mu] of [[1,1],[t1,-1],[t2,-1],[T,1]]) {
      if(l%eta)continue;
      const D=T/eta, vD=md(vT,D);
      ck(md(l*(vT-vD),T)===0);
      ck(N===Q*D*eta);
      scale+=mu;
     }
     ck(scale===+(gcd(l,T)===1));neutral++;
    }
   }
  }
 }
}
// Fully distinct prime covariance: actual additive Poisson complete mode, root and exterior sign.
for(const [r,p,r2,p2] of [[3,5,7,11],[5,7,11,3],[7,13,5,11]])
for(const C of [2,4,8,9,12,17,19])for(const k of [-8,-2,-1,1,2,8])for(const s of [-1,1]){
 const M=C*r*r2;if(gcd(p*p2,M)>1||gcd(k,r*r2)>1)continue;
 const kr=inv(k,r*r2);
 for(let x=-7;x<=13;x++){const w=x-s*C*kr;
 if(gcd(w,M)>1)continue;
 for(let h=1;h<Math.min(r,p);h++)for(let hp=1;hp<Math.min(r2,p2);hp++) {
  const A=23,Delta=h*r2*p2-hp*r*p;ck(Delta!==0);
  for(const b of [-3,1,4]) {
   const direct=s*A*(r2*h*inv(p*w,r*C)-r*hp*inv(p2*w,r2*C))+b*x;
   const rebuilt=s*A*Delta*inv(p*p2*w,M)+b*w+s*b*C*kr;
   ck(md(direct-rebuilt,M)===0);phaseSigns++;
  }
 }
 }
}
// Both signed shears, including all nonunit b_0,d lifted origins.
for(const d of [-36,-18,-12,-7,5,12,18,36]) for(let b0=0;b0<Math.abs(d);b0++)
for(const A of [2,3,4,6,12,25,31,72]) {
 const m=Math.abs(d),D=gcd(b0,m);
 const origins=Array.from({length:m},(_,i)=>i).filter(C=>md(C*b0+A,m)===0);
 ck(origins.length===(A%D===0?D:0));
 for(const C of origins) for(const l of [-3,-1,1,4])for(const be of [-4,-2,0,1,3])
 for(const k of [-3,-1,1,3])for(const s of [-1,1])for(const j of [-2,0,1]){
  const U=(i,jj)=>(A+(C+d*i)*(b0+d*jj))/d;
  const K=k*d-s*(C+d*l);
  for(const J of [0,j]){
   const UJ=U(l,be+J),VJ=k*(b0+d*(be+J))-s*UJ;
   ck(Number.isInteger(UJ)&&VJ===-s*U(l-s*k,be+J));
   ck((C+d*l)*VJ-K*UJ===-k*A);
   twoShear++;if(D>1)twoShearNonUnit++;
  }
 }
}
(typeof text==='function'?text:console.log)({twoShear,twoShearNonUnit,rows,shared,nonunitK,nonA,moving,reciprocal,neutral,phaseSigns});
