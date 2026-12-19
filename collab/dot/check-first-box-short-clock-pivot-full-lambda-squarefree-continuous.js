#!/usr/bin/env node
"use strict";
const chk=(a,m)=>{if(!a)throw Error(m)};
const vals=[101,103,107,109];
let local=0,masks=0;
for(const p of vals)for(const t of[0,.13,.21,.55,.87,1.2,2.4,3.7,83.2]){
 const eig=2*Math.cos(t*Math.log(p)),r=Math.sqrt(p)*eig/(p+1);
 for(const a of[0,1])for(const b of[0,1]){
  const young=[-1,1].reduce((s,e)=>s+(e**(a+b))/(2*(p+1)*(1+e*r)),0);
  const gram=(a===b?1:-r)/((p+1)*(1-r*r));
  chk(Math.abs(young-gram)<1e-14,"Young exact sign basis");
  const weighted=Math.sqrt(p)**a*Math.abs(gram);
  const power=b===1?(a===0?1.5:.5):1;
  chk(weighted*p**power<3,"normalized selected-dilation bound");
  local++;
 }
}
const den=4000000,v=x=>Math.round(den*x),out={};
let frames=0;
for(const x of[.14995,.15005])for(const y of[.25995,.26005])for(const dd of[.199815,.20006])
for(const p of[.49995,.5])for(const e of[.06245,.0625])for(const ff of[0,.005]){
 const N=v(x)+v(y),D=v(dd),B=v(p)+v(e)-D,J=den-N-B,U=den-N,f=v(ff),V=N-f,L=den-B-D,H=v(.004)+L+2*D-U,X=v(.004)+L+2*D-V,Y=H+2*D;
 chk(2*D<X&&X<3*D,"actual top shifted index");
 let base=v(.015)+L/4+2*D-U/2-V/4-J/4-f;
 for(let k=0;k<=2;k++)for(let j=0;k+j<=2;j++){
  let key=String(k)+j;
  let value=base-(5-k)*D/2+(Math.max(0,X-(k+j)*D)+Y)/4;
  out[key]=Math.max(value,out[key]??-Infinity);masks++;
 }
 frames++;
}
const expected={"00":-.159105,"01":-.20912,"02":-.259135,"10":-.10909,"11":-.159105,"20":-.059075};
for(const [k,x]of Object.entries(expected))chk(out[k]===v(x),"exact "+k);
console.log({local,frames,masks,exact:Object.fromEntries(Object.entries(out).map(([k,z])=>[k,z/den]))});
