#!/usr/bin/env node
"use strict";
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
const mod=(a,b)=>((a%b)+b)%b;
function inv(a,b){if(b===1)return 0;let x=mod(a,b),y=b,u=1,v=0;while(y){let q=Math.floor(x/y);[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}if(x!==1)throw Error("nonunit");return mod(u,b)}
function mu(a){let y=1;for(let p=2;p*p<=a;p++)if(a%p===0){a/=p;y=-y;if(a%p===0)return 0}return a===1?y:-y}
function divs(a){return Array.from({length:a},(_,i)=>i+1).filter(d=>a%d===0)}
const chk=(a,m)=>{if(!a)throw Error(m)};
function e(a,M){const t=2*Math.PI*mod(a,M)/M;return [Math.cos(t),Math.sin(t)]}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
const units=new Map();
function K(m,n,M){if(!units.has(M)){const a=[];for(let x=0;x<M;x++)if(gcd(x,M)===1)a.push([x,inv(x,M)]);units.set(M,a)}let y=[0,0];for(const [a,b] of units.get(M))y=add(y,e(m*a+n*b,M));return y}
function c(a,n){return divs(n).reduce((s,d)=>s+(a%d===0?d*mu(n/d):0),0)}
let reparent=0,spect=0,marks=0,crt=0,holes=0;
for(const p2 of[3,5,7])for(let q=1;q<=96;q++)
for(const b of[-q*p2,q*p2]) for(const v of[-21,-12,-7,-5,-3,-1,0,1,5,11,27])
for(const u of[-6,-5,-1,0,2,7,13])for(const T of[-15,-9,1,17]){
 const aa=u*v-T;
 const W=x=>((7*x*x+5*x)%8)-3; // arbitrarily signed original ell profile
 const old=divs(q).reduce((z,l)=>z+(p2!==gcd(p2,l)&&gcd(v,l)===1?W(l)*c(aa,l):0),0);
 let neu=0;
 for(const l of divs(q))if(aa%l===0&&gcd(v,l)===1&&gcd(l,p2)===1){
   const bet=b/(l*p2);
   const om=divs(Math.abs(bet)).reduce((z,r)=>z+(gcd(r,p2)===1&&gcd(v,r)===1?mu(r)*W(r*l):0),0);
   neu+=l*om;
 }
 chk(old===neu,"exact signed reindexing with all v/p2 gates");
 reparent++;
}
for(const r of[1,2,3,4,7])for(const l of[1,2,3,5,7,9])for(const p of[5,7])for(const q of[11,13])
if(gcd(r*l,p*q)===1)for(const v of[-11,-5,2,7])if(gcd(v,l)===1){
 const d=l*p*q,M=r*d,T=-17;
 const core=u=>((u*v-T)%l===0?1:0)*((u+7)%p===0?1-1/p:-1/p)*((u-8)%q===0?1-1/q:-1/q);
 for(const h of[-13,-7,-3,-1,0,1,3,4,7,13]){
  let a=[0,0],b=[0,0];
  for(let u=0;u<M;u++){const t=e(-h*u,M),k=core(u)/M;a=add(a,[k*t[0],k*t[1]])}
  if(h%r===0)for(let u=0;u<d;u++){const t=e(-(h/r)*u,d),k=core(u)/d;b=add(b,[k*t[0],k*t[1]])}
  chk(dist(a,b)<1e-11,"period scaling before either Fourier mask");
  if(h%r===0){chk((h%p===0)===(h/r%p===0)&&(h%q===0)===(h/r%q===0),"right masks");marks++}
  spect++;
 }
}
for(const l of[1,2,3,4,5,6,8,9,16,21])for(const [p,pp,q,qp]of[[5,5,11,13],[5,7,11,13],[13,17,5,7]])
if(gcd(l,p*pp*q*qp)===1)for(const T of[-18,1,16])if(gcd(T,p*pp*q*qp)===1)
for(const h of[-6,-2,1,3])for(const hp of[-6,-3,1,2])if(gcd(h,p*q)===1&&gcd(hp,pp*qp)===1)
for(const xi of[-q,-3,0,4,qp]){
 const P=p*pp,Q=q*qp,M=l*Q,Delta=h*pp*qp-hp*p*q;
 chk(Delta!==0,"different primitive h product");
 const vals=[K(-xi*inv(Q,l),-T*Delta*inv(P*Q,l),l),
 K(-xi*inv(l*qp,q),-T*h*inv(l*p,q),q),
 K(-xi*inv(l*q,qp),T*hp*inv(l*pp,qp),qp)];
 chk(dist(mul(mul(vals[0],vals[1]),vals[2]),K(-xi,-T*Delta*inv(P,M),M))<4e-8,"new full v CRT, including h nonunits and xi axes");
 if(xi%q===0){chk(dist(vals[1],[-1,0])<1e-9,"first right collapse");holes++}
 if(xi%qp===0){chk(dist(vals[2],[-1,0])<1e-9,"second right collapse");holes++}
 crt++;
}
const den=4000000,v=x=>Math.round(den*x),rows=[];
for(const x of[.14995,.15005])for(const y of[.25995,.26005])for(const dd of[.199815,.20006])
for(const p of[.49995,.5])for(const e0 of[.06245,.0625])for(const ff of[0,.005])for(const LL of[0,.235]){
 const N=v(x)+v(y),D=v(dd),B=v(p)+v(e0)-D,J=den-N-B,U=B+J,L=v(LL),f=v(ff),V=N-f;
 const H=v(.004)+L+2*D-U;
 rows.push([v(.005)+D+H+L/4-(V+J)/2-f,v(.003)+H-D-L/2-f,
            v(.006)+L-den/2,v(.006)+(V+L)/2-den/2,v(.004)+2*D-U,J-D,2*D-J]);
}
const hi=rows[0].map((_,i)=>Math.max(...rows.map(r=>r[i])));
for(const i of[5,6])hi[i]=Math.min(...rows.map(r=>r[i]));
chk(hi.slice(0,4).every((a,i)=>a===v([-.005750,-.265340,-.259,-.171450][i]))&&hi[4]<0&&hi[5]>0&&hi[6]>0,JSON.stringify(hi.map(x=>x/den)));
console.log({reparent,spect,marks,crt,holes,corners:rows.length,exact:hi.map(x=>x/den)});
