"use strict";
const den=10_000_000,T=64;
const sig=[1476450,1476550], gam=[272000,282500], b0=0,b1=470000,b2=500000,b3=740000;
const lowBase=1720000, adB=745000, slack=22000;
const f=(s,g,b,v)=> {
 const psi2=Math.min(v-2*s,Math.max(v,2*s)-g-2*s);
 return T*(7*s-den-g-2*b+psi2+Math.max(0,v-2*s)+2*slack)+7*den+
   14*Math.max(0,2*b+g-3*s+den/2-v);
}; // common 128*den
let maxA=-Infinity,maxB=-Infinity,hinge=-Infinity,trans=Infinity,n=0,bends=0;
for(const s of sig)for(const g of gam){
 for(const b of [b0,b1,b2,b3]){
  const t0=2*b+g-3*s+den/2,t1=2*s-g,t2=2*s;
  hinge=Math.max(hinge,t0);trans=Math.min(trans,t1);
  if(t0>=t1)throw Error("unexpected plateau debt");
  const v=b<=b1?lowBase+2*b:b===b2?2660000:2*s+g+b-adB;
  let prev=-Infinity;
  for(const x of [...new Set([0,t0,t1,t2,v].filter(x=>x>=0&&x<=v))].sort((a,b)=>a-b)){
   const ex=f(s,g,b,x);if(ex<prev)throw Error("losing monotonic v");
   prev=ex;bends++;
  }
  if(b<=b2){maxA=Math.max(maxA,f(s,g,b,v));n++;}
  if(b>=b2){const w=2*s+g+b-adB;if(w-t2<27000)throw Error("not long branch");maxB=Math.max(maxB,f(s,g,b,w));n++;}
 }
}
if(maxA!==-2016000||maxB!==-1049600||hinge!==2333150||trans!==2670400||
   !(.002+.0000125*3+.000025*2+.000175*7/64<.0022))throw Error("exact ledger");
console.log(JSON.stringify({corners:n,bends,maxA,maxB,den:2*T*den,hinge,trans,hingeDen:den}));
let axes=0, empty=0, qchecks=0;
for(const p of [11,13,17])for(const gam of [1,2,3,5,6,10,15])if(gam%p!==0)
  for (const n of [1,4,9,16,24,33,55,100,203,411,913]){
    let count=0;for(let u=1;u<=2*n;u++)if(u>n&&u%(p*gam)===0)count++;
    if(2*n<p*gam&&count!==0)throw Error("nonempty short pγ dyad");
    if(count>0&&count>3*n/(p*gam))throw Error("actual shifted counting");
    count===0?empty++:axes++;
  }
for(const dstar of [1,2,3,5,6,10,15,30])for(const pt of [11,13]){
  const q=7*11*13*17*dstar;if(q%pt!==0||q%(pt*pt)===0)throw Error("true special exponent");qchecks++;
}
const recentMax=1093750+slack+5*sig[1]/2-den/2;
if(recentMax!==-192875)throw Error("strict marked normalized ratio");
console.log(JSON.stringify({axes,empty,qchecks,recentMax,axisDen:den}));