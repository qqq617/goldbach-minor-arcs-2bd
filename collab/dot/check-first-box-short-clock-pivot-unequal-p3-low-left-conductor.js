#!/usr/bin/env node
"use strict";
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
const mod=(a,b)=>((a%b)+b)%b;
function inv(a,b){if(b===1)return 0;for(let i=1;i<b;i++)if(mod(a*i,b)===1)return i;throw Error("nonunit")}
function e(a,q){const t=2*Math.PI*mod(a,q)/q;return [Math.cos(t),Math.sin(t)]}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const ok=(x,msg)=>{if(!x)throw Error(msg)};
let displacement=0, read=0, counts=0, ie=0;
for(const p of [5,7])for(const pp of [11,13])for(const ell of[6,8,9,16])
for(const g of[1,2,3,4])if(ell%g===0)for(const R of[1,2,3,4,8])if((ell/g)%R===0)
for(const dd of[1,2,3,4])if((ell/g)%dd===0&&gcd(dd,R)===1)
for(const s of[-4,-1,1,2,3])for(const xi of[-13,-7,-5,0,1,11,35]){
 const f=2,b=-ell*3;
 if(gcd(b*g*dd*R*s*f,p*pp)!==1)continue;
 let un=[1,0],zh=[1,0];
 for(const [q,qq,A] of [[p,pp,2],[pp,p,-3]]){
  const local=xi*inv(R*qq,q),trans=b*inv(s*f,q);
  const X=Array.from({length:q},(_,i)=>i);
  const U=X.filter(x=>mod(g*dd*x-trans,q)).reduce((a,x)=>add(a,e(A*inv(g*dd*x-trans,q)-local*x,q)),[0,0]);
  const Z=X.slice(1).reduce((a,y)=>add(a,e(A*inv(y,q)-local*inv(g*dd,q)*y,q)),[0,0]);
  un=mul(un,U);zh=mul(zh,Z);
 }
 const B0=(ell/(R*g))*(-3),rhs=mul(e(-xi*B0*inv(dd*s*f,p*pp),p*pp),zh);
 ok(Math.hypot(un[0]-rhs[0],un[1]-rhs[1])<1e-8,"two local phase");
 ok(gcd(xi*B0,p*pp)===gcd(xi,p*pp),"gcd");
 displacement++;
}
let shared=0,coprime=0,fibres=0, equalCRT=0;
for(let m=1;m<=40;m++)for(const t of[-11,-6,0,1,5,12])for(const p1 of[3,5])for(const p1p of[3,5])
for(const [p3,p3p] of[[7,11],[11,7],[7,13],[13,7]]){
 const P=p1*p3,Pp=p1p*p3p;
 if(gcd(m,P*Pp)!==1)continue;
 for(const k of[-6,-4,-1,1,3,6])for(const kp of[-6,-4,-1,1,3,6]){
  if(gcd(k,P)!==1||gcd(kp,Pp)!==1)continue;
  const r=m/gcd(m,t),det=k*Pp-kp*P,R=r/gcd(r,det);
  const diff=t*(k*inv(P,m)-kp*inv(Pp,m));
  ok(det!==0,"distinct primitive product");
  ok(R===m/gcd(m,diff),"reduced product conductor");
  if(p1===p1p){
   ok(gcd(r,det)===gcd(r,k*p3p-kp*p3),"shared p1 cancellation");shared++;
  }else{ok(gcd(P,Pp)===1,"disjoint products");coprime++}
  read++;
 }
}
for(const M of[13,73,227])for(const K of[8,13,35])for(const r0 of[1,2,4,7,21]){
 for(let k=-K;k<=K;k++)if(k)for(let kp=-K;kp<=K;kp++)if(kp){
  const gg=gcd(k,kp),step=Math.max(Math.abs(k/gg),Math.abs(kp/gg));
  for(const z of[-5,-2,1,4]) {
   const sol=[];
   for(let P=M;P<2*M;P++){
    const u=kp*P+r0*z;if(u%k)continue;
    const Pp=u/k;if(Pp>=M&&Pp<2*M)sol.push([P,Pp]);
   }
   if(sol.length){
    for(const [P,Pp] of sol.slice(1)){
     const d1=P-sol[0][0],d2=Pp-sol[0][1];
     ok(d1%(k/gg)===0&&d2%(kp/gg)===0&&d1/(k/gg)===d2/(kp/gg),"primitive lattice direction");
    }
    ok(sol.length<=1+Math.floor((M-1)/step),"line endpoint");fibres++;
   }
  }
 }
}
// Equal-slot CRT differs by the real inverse p3 on the ell factor.
for(const ell of[8,9,16,23])for(const p3 of[5,7,11])if(gcd(ell,p3)===1)
for(const tj of[-6,0,1,3])for(const T of[-2,-1,1,2])
for(const x of[-5,-1,1,4])for(const y1 of[-2,1,3])for(const y3 of[-3,1,4]){
 const q=ell*p3;
 const y=mod(y1*p3*inv(p3,ell)+y3*ell*inv(ell,p3),q);
 const a=mod(-tj*p3*inv(p3,ell)-T*ell*inv(ell,p3),q);
 const literal=-tj*x*inv(p3,ell)*y1*p3-T*inv(ell,p3)*x*y3*ell;
 ok(mod(a*x*y-literal,q)===0&&gcd(a,q)===gcd(tj,ell),"equal CRT correction");equalCRT++;
}
for(let d=1;d<=45;d++)for(let N=1;N<=60;N++){
 let lhs=0,rhs=0;
 for(let n=1;n<=N;n++)lhs+=gcd(n,d);
 for(let j=1;j<=d;j++)if(d%j===0)rhs+=j*Math.floor(N/j);
 ok(lhs<=rhs,"divisor sum");counts++;
}
for(let M=1;M<=28;M++)for(let P=1;P<=M;P++)if(M%P===0)for(let v=-30;v<=30;v++){
 let got=0;
 for(let d=1;d<=M;d++)if(M%d===0&&gcd(d,P)===1&&v%d===0){
  let a=d,p=2,mu=1;
  while(p*p<=a){if(a%p===0){a/=p;mu*=-1;if(a%p===0){mu=0;break;}}p++}
  if(a>1)mu*=-1;
  got+=mu;
 }
 ok((gcd(v,P)===1?got:0)===Number(gcd(v,M)===1),"v unit IE");ie++;
}
// Exact scaled integers and dyadic rationals throughout this ledger.
let corners=[];
for(const x of[14995,15005])for(const y of[25995,26005])for(const d of[19981.5,20006])
for(const p of[49995,50000])for(const e0 of[6245,6250]){
 const N=x+y,B=p+e0-d,J=1e5-N-B;corners.push([N,J,d]);
}
let rows=[];
for(const [name,R,Lmode] of [["outside",10000,-1],["all roles",2800,54500],["identity",0,59500]]){
 let worst=[-Infinity,-Infinity,-Infinity];
 for(const [N,J,D] of corners){
  const L=Lmode<0?N+J-D:Lmode;
  const v=[800+2.5*D+(N+L)/2-1e5+(D-J)/2+.75*R,N+J-4*D,J-2*D];
  worst=worst.map((a,i)=>Math.max(a,v[i]));
 }
 rows.push([name,worst.map(x=>x/1e5)]);
}
const expected=[-.00675,-.007,-.003];
ok(rows.every((r,i)=>r[1][0]===expected[i]),"corners");
console.log({displacement,read,shared,coprime,fibres,equalCRT,counts,ie,corners:corners.length,rows});
