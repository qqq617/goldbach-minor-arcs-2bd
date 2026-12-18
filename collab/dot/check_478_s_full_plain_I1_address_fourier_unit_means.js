"use strict";
// Exact unnormalized finite address Fourier series, signed CRT, packed fibres,
// and the scalar ledger. No floating point or spectral estimate is used.
const assert=(x,s)=>{if(!x) throw Error(s)};
function mod(x,q){q=q<0n?-q:q; return (x%q+q)%q}
function gcd(x,y){x=x<0n?-x:x; y=y<0n?-y:y;while(y){[x,y]=[y,x%y]}return x}
function inv(x,q){q=q<0n?-q:q; let a=mod(x,q),b=q,u=1n,v=0n;while(b){const l=a/b;[a,b]=[b,a-l*b];[u,v]=[v,u-l*v]}assert(a===1n,"inverse");return mod(u,q);}
function same(addends){
 let m=1n; for(const [x,d] of addends) m *= d<0n?-d:d;
 return mod(addends.reduce((n,[x,d])=>n+x*(m/d),0n),m)===0n;
}
function add(a,r,c){a[Number(mod(r,BigInt(a.length)))]+=c;}
const ps=[3n,5n,7n,11n,13n,17n];
let nf=0,nr=0,na=0,nx=0,ny=0,nphase=0;
for(const q of ps)for(let j=1n;j<q;j++)for(let n0=0n;n0<q;n0++)
for(const A of (q<=11n ? Array.from({length:Number(q-1n)},(_,i)=>BigInt(i+1)) : [1n,2n,q-1n]))for(let z0=0n;z0<q;z0++){
 const Q=Number(q), alpha=mod(n0*inv(j,q),q);
 const K=Array(Q).fill(0n);
 // K numerator q^2 * (q-1), then subtract exactly the unit-hole rank one.
 for(let z=1n;z<q;z++) {
   const w0=mod((n0-A*inv(z,q))*inv(j,q),q);
   for(let w=0n;w<q;w++)
    add(K,w,((z===z0?q:0n)-1n)*((w===w0?q:0n)-1n)*(q-1n));
 }
 for(let w=0n;w<q;w++){
  const first=(z0!==0n?q:0n)-(q-1n);
  const second=(w!==alpha?q:0n)-(q-1n);
  add(K,w,-first*second);
 }
 for(let b=0n;b<q;b++){
  const T=Array(Q).fill(0n);
  for(let w=0n;w<q;w++)add(T,b*w,K[Number(w)]);
  const E=Array(Q).fill(0n);
  if(b && z0){
   const w0=mod((n0-A*inv(z0,q))*inv(j,q),q);
   add(E,b*w0,q*q*(q-1n));add(E,b*alpha,q*q);
  }
  const delta=T[0]-E[0];
  assert(T.every((v,i)=>v-E[i]===delta),"prime Fourier phase/axis");
  nf++;
 }
}
for(const [r,p,t1,t2] of [[3n,5n,7n,11n],[5n,7n,11n,13n],[7n,3n,13n,5n]]){
 const Q=r*p,T=t1*t2,N=Q*T,P=p*t2,R=r*t1;
 for(const j of [1n,19n,23n,38n,57n,361n,415n]){
  if(gcd(j,N)!==1n)continue;
  for(const lambda of [-9n,-4n,-1n,1n,2n,3n,7n]){
   if(gcd(lambda,j)!==1n)continue;
   for(const k of [-19n,-9n,-4n,1n,4n,19n]){
    if(gcd(k,P)!==1n)continue;
    for(const A of [2n,17n,19n,121n,361n]){
     if(gcd(A,N)!==1n)continue;
     const n0=mod(A*inv(lambda,j),j);
     for(const e of [-1n,1n]){
      const L=lambda*k+e*j;if(!L)continue;
      const z0=mod(lambda+e*j*inv(k,P),P);
      assert(gcd(z0,P)===gcd(L,P),"unit mask");
      for(const h of [-2n,-1n,1n,2n])for(const a of [-3n,-1n,1n,4n]){
       if(gcd(h,Q)!==1n || gcd(a,T)!==1n)continue;
       const D=e*T*h+Q*a;
       assert(same([[D*n0,j*N],[-D*n0*inv(j,N),N],[-A*D*inv(lambda*N,j),j]]),"n0 factor");
       assert(same([[A*D*inv(lambda*N,j),j],[-e*A*h*inv(lambda*Q,j),j],[-A*a*inv(lambda*T,j),j]]),"passive packet factors");
       nr++;
       if(gcd(j,k)!==1n || gcd(L,N)!==1n) continue;
       assert(same([[A*D*inv(lambda*N,j),j],[e*A*h*inv(r*j*z0,p),p],[A*a*inv(t1*j*z0,t2),t2],[-A*D*k*inv(R*L,j*P),j*P]]),"combined CRT phase");
       assert(same([[A*D*k*inv(R*L,j*P),j*P],[A*D*k*inv(j*P,R*L),R*L],[-A*D*k,j*N*L]]),"signed reciprocity");
       assert(same([[-A*D*k*inv(j*P,R*L),R*L],[e*A*k*h*inv(p*j,r*L),r*L],[A*k*a*inv(t2*j,t1*L),t1*L]]),"genuine moving periods");
       if(!same([[-A*D*k*inv(j*P,R*L),R*L],[A*D*k*inv(j*N,L),L]]))nphase++;
       na++;
      }
     }
    }
   }
  }
 }
}
// Each true signed-frequency collision has its prescribed integer wrap.
// Count unique reduced fractions once even when m=1, and test labelled fibres.
for(const m of [1n,2n,17n,19n,23n,89n,137n,221n])for(const cap of [3n,6n,11n]){
 const rows=[];
 for(const p of ps)for(const r of ps)if(p!==r&&gcd(p*r,m)===1n)
 for(let h=-cap;h<=cap;h++)if(h!==0n&&gcd(h,p*r)===1n)rows.push([h,p*r]);
 for(const [h,Q] of rows) for(const [hh,QQ] of rows) {
  if(mod(h*QQ-hh*Q,m)!==0n)continue;
  const w=(h*QQ-hh*Q)/m;
  assert(mod(QQ-w*m*inv(h,Q),Q)===0n,"exact collision fibre");
  assert(hh===(h*QQ-w*m)/Q,"unique signed numerator");
  nx++;
 }
}
for(let p of ps)for(let j of [23n,31n,34n,69n])for(let k of [-4n,-1n,1n,8n])
for(let lam=-13n;lam<=13n;lam++)for(let e of [-1n,1n]){
 let L=k*lam+e*j;if(!L || gcd(lam,j)!==1n || gcd(k,p)!==1n)continue;
 assert((mod(L,p)===0n)===(mod(lam+e*j*inv(k,p),p)===0n),"lambda holes");
 ny++;
}
// Exponents in units 1e-7; output numerator over 2e7.
let worst=-1000000000;
for (const s of [1476450,1476550]) for (const g of [272000,282500])
for (const kLoss of [0,10000]) for(const mLoss of [0,10000])
for(const vLoss of [0,10000]){
 // log J=(1+g-s+kLoss-mLoss-vLoss)/2:
 // K lower by kLoss raises M_nat, so raises J.
 const J2=10000000+g-s+kLoss-mLoss-vLoss;
 const Jmin2=8775450;
 assert(J2>=Jmin2,"J lower corner");
 const maxS3overJ2=Math.max(0,6*s-Jmin2);
 const margin4=4*99000+2*(g-s)+maxS3overJ2;
 worst=Math.max(worst,margin4);
}
assert(worst===-1908250,"exact correlated margin");
const conservative=4*99000+2*(282500-1476450)+(6*1476550-8775450);
assert(conservative===-1908050 && worst <= conservative,"exact independent-envelope margin");
assert(nphase>0,"test must detect lost r,t1 phase");
console.log({local_fourier:nf,passive_reciprocity:nr,active_crt_reciprocity:na,discarded_relative_phase_counterchecks:nphase,collision_rows:nx,lambda_holes:ny,exact_correlated_ratio:[worst,40000000],safe_ratio:[conservative,40000000]});
