#!/usr/bin/env node
"use strict";
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
const mod=(a,b)=>((a%b)+b)%b;
function inv(a,b){if(b===1)return 0;let x=mod(a,b),y=b,u=1,v=0;while(y){let q=Math.floor(x/y);[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}if(x!==1)throw Error("nonunit");return mod(u,b)}
const chk=(a,m)=>{if(!a)throw Error(m)};
let rows=0,shared=0,twice=0,old=0,inject=0,domain=0;
for(const l of[1,2,3,4,5,6,7,10,11,13,14,15,20,21,22,25,30,35,55,65,77])
for(const [p,pp,q,qp]of[[17,19,5,7],[17,17,5,11],[19,23,11,13]])
if(gcd(l,p*pp)===1)
for(const [T,B,f]of[[-21,2,3],[2,3,2],[18,-2,4]])
if(gcd(T*B*f,p*pp*q*qp)===1)
for(const s of[-19,-11,-3,1,3,4,8,15])if(gcd(s,p*pp*q*qp)===1)
for(const [h,hp] of[[-4,1],[1,3],[2,-4],[3,-3]])if(gcd(h,p*q)===1&&gcd(hp,pp*qp)===1){
 const Q=q*qp,P=p*pp,M=l*Q,Delta=h*pp*qp-hp*p*q;
 chk(Delta!==0,"nonzero true determinant");
 for(let v=-l;v<=l;v++)if(gcd(v,l)===1){
   let y=v-l*B*inv(s*f,Q), yq=v-l*B*inv(s*f,q), yqp=v-l*B*inv(s*f,qp);
   chk(mod(y,l*q)===mod(yq,l*q)&&mod(y,l*qp)===mod(yqp,l*qp),"common lift at shared powers");
   chk((gcd(y,M)===1)===(gcd(yq,l*q)===1&&gcd(yqp,l*qp)===1),"actual holes exact");
   domain++;
   if(gcd(y,M)!==1)continue;
   const lhs=-T*h*qp*inv(p*yq,l*q)+T*hp*q*inv(pp*yqp,l*qp);
   const rhs=-T*Delta*inv(P*y,M);
   chk(mod(lhs-rhs,M)===0,"common finite phase at all actual levels");
   if(gcd(l,q)===1){
     const lhs0=-T*h*inv(l*p*(v-l*B*inv(s*f,q)),q);
     const lhs1=-T*h*inv(q*p*v,l);
     chk(mod(-T*h*inv(p*yq,l*q)-l*lhs0-q*lhs1,l*q)===0,"actual old legal CRT");
     old++;
   }
   if(l%q===0||l%qp===0)shared++;
   if(l%q===0&&l%qp===0)twice++;
   if(l%q===0){
     const yr=mod(yq,l*q), recovered=inv(B,q)*((v-yr)/l);
     chk(Number.isInteger(recovered)&&mod(recovered-inv(s*f,q),q)===0,"unique recovered s with shared q");
     inject++;
   }
   rows++;
 }
}
const den=4000000,v=x=>Math.round(den*x),cases=[];
for(const x of[.14995,.15005])for(const y of[.25995,.26005])for(const dd of[.199815,.20006])
for(const p of[.49995,.5])for(const e0 of[.06245,.0625])for(const ff of[0,.005]){
 const N=v(x)+v(y),D=v(dd),B=v(p)+v(e0)-D,L=den-B-D,V=N-v(ff);
 cases.push([v(.006)+L-den/2-D/2,v(.006)+(V+L-den-D)/2]);
}
const hi=cases[0].map((_,i)=>Math.max(...cases.map(r=>r[i])));
chk(hi[0]===v(-.1563075)&&hi[1]===v(-.1700575),JSON.stringify(hi.map(x=>x/den)));
console.log({rows,domain,shared,twice,old,inject,corners:cases.length,exact:hi.map(x=>x/den)});
