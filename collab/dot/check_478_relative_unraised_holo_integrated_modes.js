"use strict";
const assert=(x,t)=>{if(!x)throw Error(t);};
const unit=1e-7, R=2000, sep=3*R/2, ledger=sep+2000;
assert(sep===3000&&ledger===5000,"three-dimensional scaled Fourier ell-one");
function X(s,g,b,v){return -b+(v-2*s-g)/2+375;}
function E(s,g,b,v,h){
  return 3.5*s-5000000-g/2-b+(h-s)/2+ledger
  +(Math.max(v,2*s)-2*s-g)/2+X(s,g,b,v);
}
const max=[-Infinity,-Infinity,-Infinity],rad=[-Infinity,-Infinity,-Infinity];
let corners=0,monotone=0;
for(const s of [1476450,1476550])for(const g of [272000,282500]){
 for(const b of [0,740000]){
  const v=2*s+g-40000+2*b;
  assert(v>2*s,"frequency endpoint outside period floor");
  max[0]=Math.max(max[0],E(s,g,b,v,s));rad[0]=Math.max(rad[0],X(s,g,b,v));
  corners++;
 }
 for(const [row,bs,h] of [[1,[21000,740000],s],[2,[4500,740000],1412000]]){
  for(const b of bs){
   const v=2*s+g+2250;
   max[row]=Math.max(max[row],E(s,g,b,v,h));rad[row]=Math.max(rad[row],X(s,g,b,v));
   corners++;
  }
 }
 for(const b of [0,4500,21000,740000]){
  const vs=[0,2*s-1,2*s,2*s+1,2*s+g+2250];
  for(let i=1;i<vs.length;i++){
    assert(E(s,g,b,vs[i],s)>=E(s,g,b,vs[i-1],s),"whole monotone short-period floor");
    monotone++;
  }
 }
}
assert(max[0]===-2700&&max[1]===-2450&&max[2]===-1725,"physical endpoints");
assert(rad[0]===-19625&&rad[1]===-19500&&rad[2]===-3000,"literal small support");
console.log(JSON.stringify({corners,monotone,max,rad,R,sep,ledger,units:unit},null,2));