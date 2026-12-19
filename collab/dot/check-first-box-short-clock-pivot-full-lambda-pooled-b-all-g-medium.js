#!/usr/bin/env node
"use strict";
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
const mod=(a,b)=>((a%b)+b)%b;
const chk=(a,m)=>{if(!a)throw Error(m)};
let congr=0,no=0,modd=0,sol=0,window=0;
for(let L=1;L<=96;L++)for(const v of[-72,-21,-12,-5,-1,1,4,6,10,22,51,72])
for(const T of[-36,-18,-7,-1,1,8,12,27])
for(let u=-21;u<=21;u++){
 const g=gcd(v,L),l=L/g,w=v/g;
 const lhs=mod(u*v-T,L)===0;
 const rhs=T%g===0&&mod(u*w-T/g,l)===0;
 chk(lhs===rhs&&gcd(w,l)===1,"true full indicator lift; gamma need not divide old r");
 congr++;if(T%g)no++;
}
for(const d of[-23,-12,-4,1,2,3,17,29])for(const g of[1,2,3,7,11,42,102])
for(const R of[5*11,7*13,3*13])if(gcd(R,d)===1)
for(const hp of[-5,-2,-1,1,7])for(const K of[-97,-42,-6,0,1,2,42,97]){
 const hMin=-50,hMax=50,dAbs=Math.abs(d),t=gcd(g,dAbs),period=dAbs/t;
 let rr=[];
 for(let h=hMin;h<=hMax;h++){
  let D=h*R-hp*31;
  if(mod(g*D-K,dAbs)===0)rr.push(h);
 }
 if(K%t)chk(rr.length===0,"congruence gamma gcd obstruction");
 if(rr.length>1)chk(rr.every((z,i)=>i===0||z-rr[i-1]===period),"true reduced d progression");
 let H0=100*g,H1=100;
 chk(H0>=dAbs&&rr.length<=1+2*H1*t/dAbs&&rr.length<=3*H1*g/dAbs,"endpoint after theta shortens h");
 modd++;sol+=rr.length;
}
for(const V of[10,21,130])for(const g of[1,2,5,8])for(const q of[7,11])for(const l of[2,5,12,25])
for(const B of[-11,-7,-3,1,2,7,11])for(const f of[1,2,3])for(const s of[-5,-1,1,3,7,13])
if(gcd(s*f,q)===1){
 const b=g*l*B;
 const oldShift=b/g;
 chk(oldShift===l*B,"exact v shift scaled by gamma");
 chk(mod(g*l*B, g*l*q)/g===mod(l*B,l*q),"real translation analogue");
 window++;
}
console.log({congr,no,modd,sol,window});
