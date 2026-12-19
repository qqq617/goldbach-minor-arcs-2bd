"use strict";
const as=(b,m)=>{if(!b)throw Error(m)},mod=(a,b)=>(a%b+b)%b;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,b){if(b===1)return 0;let x=mod(a,b),y=b,s=1,t=0;while(y){const q=Math.floor(x/y);[x,y]=[y,x-q*y];[s,t]=[t,s-q*t];}as(x===1,"unit inverse");return mod(s,b);}
const cop=(a,q)=>gcd(a,q)===1, hit=(a,q)=>Number(mod(a,q)===0), unit=(a,q)=>Number(cop(a,q));
let forward=0,reverse=0,combined=0,sharedQ=0,sharedT=0,zeroxi=0,nzA=0,nzN=0,defect=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[5,3,11,7]]){
const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,pI=inv(P,R),io=p*t2*pI;
as(mod(io,r)===1&&mod(io,t1)===1&&mod(io,p)===0&&mod(io,t2)===0,"full idempotent");
for(const A of [13,19])for(const k of [1,-2])for(const eps of [1,-1])
for(const C of [1,2,r,p,r*r,t1,t2,t1*t1,t2*t2,r*t1,t1*t2]){
const seeds=[[-1,0,1],[0,0,1],[0,1,1],[A,1,1],[1,A,1],[A,-1,1],[-A,-1,1]];
if(C===1){for(let n=1;n<=Q;n++)seeds.push([n,0,1]);for(let n=1;n<=Q*t2;n++)if(hit(2*n-A,p)&&hit(2*(n+eps*k)-A,r)&&hit(n-A,t2))seeds.push([n,1,1]);}
const cases=[1,t1,t2,T].map(b=>{
 const Tp=T/b,d=t1/gcd(t1,b),zeta=Tp/d,c=Q*b*C,L=d*c,allowed=cop(C,Tp);
 const Us={};
 for(const u of [1,Q-1]){
  const z=mod(u*inv(T,Q),Q);Us[u]=[];
  for(let l=0;l<b;l++)if(cop(l,b)){
   const U=Tp*(l*Q+z*b);
   as(cop(U,Q*b)&&mod(U,Q)===u,"true numerator and fixed u");
   Us[u].push(inv(U,Q*b));
  }
 }
 return {b,Tp,d,zeta,c,L,allowed,Us};
});
function direct(n,xi,u,{b,Tp,d,zeta,c,L,allowed,Us}){
 if(!allowed||n%zeta!==0)return 0;
 const wrep=mod(n/zeta+eps*k*(L/R)*pI,L);
 if(wrep%d!==0)return 0;
 const w=wrep/d;
 if(!cop(w,c))return 0;
 const K=A*inv(Tp*w,c);
 return Us[u].reduce((z,H)=>z+hit(xi+C*H-K,c),0);
}
for(const o of cases){
 if(!o.allowed)continue;
 let {b,Tp,d,zeta,c,L,Us}=o;
 for(const u of [1,Q-1])for(const H of [Us[u][0],Us[u].at(-1)])for(const w of [1,c-1,2])if(cop(w,c)){
  const beta=mod(d*w-eps*k*(L/R)*pI,L),xi=mod(A*inv(Tp*w,c)-C*H,c),n=zeta*beta;
  const n1=n+eps*k*C,D=(n*xi-A)/C,D1=D+eps*k*xi;
  as(direct(n,xi,u,o)===1,"one exact raw row");
  as(Number.isInteger(D)&&cop(n,C),"division before mod");
  as(hit(D*u+n,p)&&hit(D1*u+n1,r),"full-active r,p invariant");
  as(mod(Tp*w-n-eps*k*C*io,L)===0,"first lock");
  seeds.push([n,xi,u],[n-zeta*L,xi-c,u],[n,xi+1,u]);
  forward++;if(!cop(C,Q))sharedQ++;if(!cop(C,T))sharedT++;
 }
}
for(const [n,xi,u] of seeds){
 const n1=n+eps*k*C,A0=n*xi-A,ok=A0%C===0&&cop(n,C);
 const D=ok?A0/C:0,D1=D+eps*k*xi;
 const rp=ok&&hit(D*u+n,p)&&hit(D1*u+n1,r);
 if(A0===0)nzA++;if(n===0||n1===0)nzN++;
 if(rp){as(n&&n1&&D&&D1,"no corresponding base zeros");if(xi===0)zeroxi++;}
 let w=0;
 for(const o of cases){
  const s1=o.b%t1===0,s2=o.b%t2===0;
  const ct=direct(n,xi,u,o);
  const ex=Number(rp)*(s1?unit(n1*D1,t1):hit(n1,t1))*(s2?unit(n*D,t2):hit(n,t2));
  as(ct===ex,"exact first+second comparison");
  w+=(s1?-1:t1-1)*(s2?-1:t2-1)*ct;reverse++;
 }
 const prod=Number(rp)*(t1*hit(n1,t1)-1+hit(D1,t1))*(t2*hit(n,t2)-1+hit(D,t2));
 as(w===prod,"entire primitive IE");
 if(rp&&(hit(D1,t1)||hit(D,t2)))defect++;
 combined++;
}
}
}
console.log(JSON.stringify({forward,reverse,combined,sharedQ,sharedT,zeroxi,nzA,nzN,defect}));
as(forward&&reverse&&combined&&sharedQ&&sharedT&&zeroxi&&nzA&&nzN&&defect,"all test classes nonempty");