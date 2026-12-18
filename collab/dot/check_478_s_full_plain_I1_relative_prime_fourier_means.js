"use strict";
const assert=(v,s)=>{if(!v) throw Error(s)};
const abs=x=>x<0n?-x:x;
const mod=(x,q)=>(x%abs(q)+abs(q))%abs(q);
function gcd(x,y){x=abs(x);y=abs(y);while(y){[x,y]=[y,x%y]}return x}
function inv(x,q){q=abs(q);let a=mod(x,q),b=q,u=1n,v=0n;while(b){const d=a/b;[a,b]=[b,a-d*b];[u,v]=[v,u-d*v]}assert(a===1n,"inverse unit");return mod(u,q);}
function same(ts){let m=1n;for(const [v,q] of ts)m*=abs(q);return mod(ts.reduce((s,[v,q])=>s+v*(m/q),0n),m)===0n;}
let total=0, kBad=0, shared=0, neg=0, ramified=0, local=0, primeCounter=0;
for(const q of [3n,5n,7n,11n,13n,17n,19n,23n,29n])for(let C=1n;C<q;C++){
 const values=new Set();
 for(let j=1n;j<q;j++)values.add(mod(C*inv(j,q),q).toString());
 assert(values.size===Number(q-1n) && !values.has("0"),"finite unit additive mean");
 local++;
}
for(const [r,p,t1,t2] of [[5n,7n,11n,13n],[7n,11n,13n,17n],[11n,13n,17n,19n],[13n,17n,19n,23n]]){
 const Q=r*p,T=t1*t2,N=Q*T,P=p*t2,R=r*t1;
 for(const j of [4n,9n,12n,15n,16n,24n,27n,36n,45n,48n,49n,63n,75n,90n,96n,121n,150n,243n,341n]){
  if(gcd(j,N)!==1n) continue;
  for(const k of [-35n,-27n,-12n,-9n,-7n,-6n,-4n,-3n,-2n,-1n,1n,2n,3n,4n,6n,8n,9n,12n,25n]){
   if(abs(k)>=r || abs(k)>=p || abs(k)>=t1 || abs(k)>=t2 || gcd(k,P)!==1n)continue;
   let j1=j;
   while(gcd(j1,k)>1n)j1/=gcd(j1,k);
   const b=j/j1,d=gcd(b,k),b1=b/d,k1=k/d;
   assert(gcd(j1,k*b)===1n && gcd(b1,k1)===1n,"supported part");
   for(const lambda of [-11n,-5n,-2n,-1n,1n,2n,5n,7n,11n]){
    if(gcd(lambda,j)!==1n) continue;
    for(const e of [-1n,1n]){
     const L=k*lambda+e*j;if(!L || gcd(L,N)!==1n)continue;
     const L1=L/d,z=lambda+e*j*inv(k,P);
     assert(L1===k1*lambda+e*b1*j1 && gcd(L1,j1*k1*P)===1n,"L1 exact");
     for(const A of [1n,2n,3n,19n,77n,121n]){
      if(gcd(A,N*k)!==1n)continue;
      const q0=b*abs(L1)/gcd(A*k1,b*L1), mult=A*k1/gcd(A*k1,b*L1);
      assert(gcd(mult,q0)===1n && gcd(Q*T*j1,q0)===1n && q0>=abs(L)/(d*gcd(A,L)),"true common period");
      if(gcd(A,L)>1n)ramified++;
      for(const h of [-2n,1n,2n])for(const a of [-3n,-1n,1n,3n]){
       if(gcd(h,Q)!==1n || gcd(a,T)!==1n) continue;
       const D=e*T*h+Q*a;
       assert(same([[A*D*inv(R*z,j*P),j*P],[-A*D*inv(N*lambda*j1,b),b],[-A*D*k1*inv(b*R*L1,j1*P),j1*P]]),"exact b CRT");
       assert(same([[A*D*k1*inv(b*R*L1,j1*P),j1*P],[A*D*k1*inv(j1*P,b*R*L1),b*R*L1],[-A*D*k,N*j*L]]),"signed b reciprocity");
       assert(same([[A*D*inv(N*lambda*j1,b),b],[-e*A*h*inv(Q*lambda*j1,b),b],[-A*a*inv(T*lambda*j1,b),b]]),"frozen b factors");
       assert(same([[-A*D*k1*inv(j1*P,b*R*L1),b*R*L1],
         [e*A*k1*h*inv(Q*j1,b*L1),b*L1],[A*k1*a*inv(T*j1,b*L1),b*L1],
         [e*A*k1*h*inv(p*b*j1*L1,r),r],[A*k1*a*inv(t2*b*j1*L1,t1),t1]]),"relative prime factors");
       const s=L1<0n?-1n:1n;
       assert(same([[e*A*k1*h*inv(Q*j1,b*L1),b*L1],[-s*e*mult*h*inv(Q*j1,q0),q0]]),"effective signed common modulus");
       assert(gcd(e*A*k1*h*inv(p*b*L1,r),r)===1n && gcd(A*k1*a*inv(t2*b*L1,t1),t1)===1n,"both unit means legal");
       if(!same([[e*A*k1*h*inv(p*b*j1*L1,r),r],[A*k1*a*inv(t2*b*j1*L1,t1),t1]]))primeCounter++;
       if(gcd(j,k)>1n)kBad++;
       if(gcd(b,L1)>1n)shared++;
       if(L1<0n)neg++;
       total++;
      }
     }
    }
   }
  }
 }
}
assert(kBad && shared && neg && ramified && primeCounter,"all exceptional signed branches actually exercised");
// Scale exponents in units of 1e-7; compare over 4e7 to keep half J exact.
const delta=5000, eta=1000, fixed4=4*(8*(delta+30000)+4*delta+10000)+6*eta;
assert(fixed4===1246000,"complete real/support cost");
let correlated=-1000000000;
for(const sig of [1476450,1476550])for(const g of [272000,282500]){
 for(const kLoss of [0,10000])for(const mLoss of [0,10000])for(const vLoss of [0,10000]){
  const J2=10000000+g-sig+kLoss-mLoss-vLoss;
  const loss=Math.max(0,6*sig-J2);
  correlated=Math.max(correlated,fixed4+4*g-2*sig+loss);
 }
}
const safe=fixed4+4*282500-2*1476450+6*1476550-8775450;
assert(safe===-493050 && correlated<=safe,"exact safe exponent");
console.log({local_unit_means:local, exact_signed_rows:total, actual_nonunit_jk:kBad, shared_bL1:shared,signed_negative:neg,A_gcd_labels:ramified,missing_r_t1_counterrows:primeCounter,correlated_ratio:[correlated,40000000],safe_ratio:[safe,40000000]});
